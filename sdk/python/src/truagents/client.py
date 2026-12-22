"""Partner-facing sync and async client wrappers.

Wrap `truagents.generated.AuthenticatedClient` and add:

- Auto-refreshing bearer-token injection via `TokenManager`.
- Retries for `NetworkError`, `ServerError`, and `RateLimited` following
  `RetryPolicy` (exponential backoff for transport-level failures;
  `Retry-After`-honouring, `retry_after_cap`-bounded delay for 429).
- A `User-Agent` header of the form `TruAgents-Python-SDK/{version}`.
- Observability hooks fired around every API request.
- Typed `truagents.errors.*` exceptions on non-2xx responses.

A `TokenExpired` on an API endpoint is NOT auto-remedied at this layer. A
mid-flight 401 signals credentials revoked externally; partners see the typed
exception (frozen contract per PRD).
"""

from __future__ import annotations

import asyncio
import time
from typing import TYPE_CHECKING, Any, TypedDict
from uuid import UUID

import httpx2

from truagents import errors
from truagents.__version__ import __version__
from truagents.auth import TokenManager
from truagents.generated import AuthenticatedClient
from truagents.generated.api.campaign_runs import (
    create_campaign_trigger,
    get_campaign_run,
    launch_campaign_run,
    list_campaign_runs,
)
from truagents.generated.api.contacts import upsert_contacts
from truagents.generated.api.email_unsubscribe import (
    add_email_unsubscribes,
    list_email_unsubscribes,
    remove_email_unsubscribes,
)
from truagents.generated.api.sms_unsubscribe import (
    add_sms_unsubscribes,
    list_sms_unsubscribes,
    remove_sms_unsubscribes,
)
from truagents.generated.api.unsubscribe_groups import list_unsubscribe_groups
from truagents.generated.api.verification import (
    create_verification_inbound,
    create_verification_outbound,
    get_verification_run,
    list_verification_runs,
)
from truagents.generated.api.voice_unsubscribe import (
    add_phone_unsubscribes,
    list_phone_unsubscribes,
    remove_phone_unsubscribes,
)
from truagents.observability import Hooks, Request, Response
from truagents.retry import DEFAULT_RETRY_POLICY, RetryPolicy

if TYPE_CHECKING:  # pragma: no cover
    from truagents.generated.models import (
        CampaignLaunchImmediateRequest,
        CampaignLaunchResponse,
        CampaignLaunchScheduleRequest,
        CampaignRunList,
        CampaignRunMetadata,
        CampaignTriggerResponse,
        ContactsBatchRequest,
        ContactsBatchResponse,
    )
    from truagents.generated.models.email_unsubscribe_batch_request import (
        EmailUnsubscribeBatchRequest,
    )
    from truagents.generated.models.email_unsubscribe_batch_response import (
        EmailUnsubscribeBatchResponse,
    )
    from truagents.generated.models.email_unsubscribe_list_response import (
        EmailUnsubscribeListResponse,
    )
    from truagents.generated.models.phone_unsubscribe_batch_request import (
        PhoneUnsubscribeBatchRequest,
    )
    from truagents.generated.models.phone_unsubscribe_batch_response import (
        PhoneUnsubscribeBatchResponse,
    )
    from truagents.generated.models.phone_unsubscribe_list_response import (
        PhoneUnsubscribeListResponse,
    )
    from truagents.generated.models.unsubscribe_groups_response import (
        UnsubscribeGroupsResponse,
    )
    from truagents.generated.models.verification_accepted import VerificationAccepted
    from truagents.generated.models.verification_inbound_request_type_0 import (
        VerificationInboundRequestType0,
    )
    from truagents.generated.models.verification_inbound_request_type_1 import (
        VerificationInboundRequestType1,
    )
    from truagents.generated.models.verification_inbound_request_type_2 import (
        VerificationInboundRequestType2,
    )
    from truagents.generated.models.verification_inbound_request_type_3 import (
        VerificationInboundRequestType3,
    )
    from truagents.generated.models.verification_outbound_request_type_0 import (
        VerificationOutboundRequestType0,
    )
    from truagents.generated.models.verification_outbound_request_type_1 import (
        VerificationOutboundRequestType1,
    )
    from truagents.generated.models.verification_outbound_request_type_2 import (
        VerificationOutboundRequestType2,
    )
    from truagents.generated.models.verification_outbound_request_type_3 import (
        VerificationOutboundRequestType3,
    )
    from truagents.generated.models.verification_run_failed import VerificationRunFailed
    from truagents.generated.models.verification_run_list import VerificationRunList
    from truagents.generated.models.verification_run_pending import VerificationRunPending
    from truagents.generated.models.verification_run_running import VerificationRunRunning
    from truagents.generated.models.verification_run_success import VerificationRunSuccess

    CampaignLaunchBody = CampaignLaunchImmediateRequest | CampaignLaunchScheduleRequest
    VerificationOutboundBody = (
        VerificationOutboundRequestType0
        | VerificationOutboundRequestType1
        | VerificationOutboundRequestType2
        | VerificationOutboundRequestType3
    )
    VerificationInboundBody = (
        VerificationInboundRequestType0
        | VerificationInboundRequestType1
        | VerificationInboundRequestType2
        | VerificationInboundRequestType3
    )
    VerificationRun = VerificationRunPending | VerificationRunRunning | VerificationRunFailed | VerificationRunSuccess


class _CampaignRunRequiredFields(TypedDict):
    campaign_id: str


class CampaignRunAddRequest(_CampaignRunRequiredFields, total=False):
    """Supply email or phone. The generator treats this anyOf body as raw JSON."""

    email: str
    phone: str
    name: str
    timezone: str
    data: dict[str, Any]
    org_slug: str


USER_AGENT_TEMPLATE = "TruAgents-Python-SDK/{version}"
_AUTH_HEADER = "Authorization"
_CLIENT_TOKEN_HEADER = "Token"
_REDACTED_CREDENTIAL = "<redacted>"


class _ClientBase:
    """Shared configuration surface between `Client` and `AsyncClient`."""

    def __init__(
        self,
        client_id: str | None = None,
        client_secret: str | None = None,
        *,
        client_token: str | None = None,
        base_url: str = "https://api.truagents.com",
        timeout: float = 30.0,
        retry: RetryPolicy = DEFAULT_RETRY_POLICY,
        hooks: Hooks | None = None,
        token_manager: TokenManager | None = None,
    ) -> None:
        oauth_args = client_id is not None or client_secret is not None or token_manager is not None
        if client_token is not None and oauth_args:
            raise ValueError("Pass client_token or OAuth credentials, not both.")
        if client_token is not None and not client_token.strip():
            raise ValueError("client_token is empty.")
        if client_token is None and token_manager is None and (not client_id or not client_secret):
            raise ValueError("Pass client_id and client_secret, or client_token.")
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._retry = retry
        self._hooks = hooks or Hooks()
        self._client_token = client_token
        if client_token is not None:
            self._token_manager = None
            self._authenticated = AuthenticatedClient(
                base_url=self._base_url,
                token=client_token,
                prefix="",
                auth_header_name=_CLIENT_TOKEN_HEADER,
                timeout=httpx2.Timeout(timeout),
                headers={"User-Agent": self.user_agent},
            )
            return
        self._token_manager = token_manager or TokenManager(
            client_id=client_id or "",
            client_secret=client_secret or "",
            base_url=self._base_url,
            timeout=timeout,
            hooks=self._hooks,
        )
        self._authenticated = AuthenticatedClient(
            base_url=self._base_url,
            token="",
            timeout=httpx2.Timeout(timeout),
            headers={"User-Agent": self.user_agent},
        )

    @property
    def user_agent(self) -> str:
        return USER_AGENT_TEMPLATE.format(version=__version__)

    def _request_snapshot(self, method_name: str) -> Request:
        if self._client_token is not None:
            credential = {_CLIENT_TOKEN_HEADER: _REDACTED_CREDENTIAL}
        else:
            credential = {_AUTH_HEADER: _REDACTED_CREDENTIAL}
        return Request(
            method=method_name,
            url=self._base_url,
            headers={"User-Agent": self.user_agent, **credential},
            body=None,
        )

    def _emit_response(self, response: Any, elapsed_ms: float) -> None:
        self._hooks.emit_response(
            Response(
                status_code=int(response.status_code),
                headers=dict(response.headers),
                body=response.content,
            ),
            elapsed_ms,
        )

    def _to_httpx_response(self, response: Any) -> httpx2.Response:
        return httpx2.Response(
            status_code=int(response.status_code),
            headers=dict(response.headers),
            content=response.content,
        )

    def _credential_header(self, token: str) -> tuple[str, str]:
        if self._client_token is not None:
            return _CLIENT_TOKEN_HEADER, token
        return _AUTH_HEADER, f"Bearer {token}"


class Client(_ClientBase):
    """Synchronous client for the TruAgents public API."""

    def list_unsubscribe_groups(self, **params: Any) -> UnsubscribeGroupsResponse:
        return self._call_resource_sync(
            "list_unsubscribe_groups",
            lambda client: list_unsubscribe_groups.sync_detailed(client=client, **params),
        )

    def list_email_unsubscribes(self, **params: Any) -> EmailUnsubscribeListResponse:
        return self._call_resource_sync(
            "list_email_unsubscribes",
            lambda client: list_email_unsubscribes.sync_detailed(client=client, **params),
        )

    def add_email_unsubscribes(self, batch: EmailUnsubscribeBatchRequest) -> EmailUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "add_email_unsubscribes",
            lambda client: add_email_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def remove_email_unsubscribes(self, batch: EmailUnsubscribeBatchRequest) -> EmailUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "remove_email_unsubscribes",
            lambda client: remove_email_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def list_sms_unsubscribes(self, **params: Any) -> PhoneUnsubscribeListResponse:
        return self._call_resource_sync(
            "list_sms_unsubscribes",
            lambda client: list_sms_unsubscribes.sync_detailed(client=client, **params),
        )

    def add_sms_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "add_sms_unsubscribes",
            lambda client: add_sms_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def remove_sms_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "remove_sms_unsubscribes",
            lambda client: remove_sms_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def list_voice_unsubscribes(self, **params: Any) -> PhoneUnsubscribeListResponse:
        return self._call_resource_sync(
            "list_voice_unsubscribes",
            lambda client: list_phone_unsubscribes.sync_detailed(client=client, **params),
        )

    def add_voice_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "add_voice_unsubscribes",
            lambda client: add_phone_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def remove_voice_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return self._call_resource_sync(
            "remove_voice_unsubscribes",
            lambda client: remove_phone_unsubscribes.sync_detailed(client=client, body=batch),
        )

    def upsert_contacts(self, batch: ContactsBatchRequest) -> ContactsBatchResponse:
        return self._call_resource_sync(
            "upsert_contacts",
            lambda client: upsert_contacts.sync_detailed(client=client, body=batch),
            repeat_request=False,
        )

    def create_campaign_trigger(self, body: CampaignRunAddRequest) -> CampaignTriggerResponse:
        return self._call_resource_sync(
            "create_campaign_trigger",
            lambda client: create_campaign_trigger.sync_detailed(client=client, body=body),
            repeat_request=False,
        )

    def launch_campaign_run(self, body: CampaignLaunchBody) -> CampaignLaunchResponse:
        return self._call_resource_sync(
            "launch_campaign_run",
            lambda client: launch_campaign_run.sync_detailed(client=client, body=body),
            repeat_request=False,
        )

    def list_campaign_runs(self, **params: Any) -> CampaignRunList:
        return self._call_resource_sync(
            "list_campaign_runs",
            lambda client: list_campaign_runs.sync_detailed(client=client, **params),
        )

    def get_campaign_run(self, run_id: str, **params: Any) -> CampaignRunMetadata:
        return self._call_resource_sync(
            "get_campaign_run",
            lambda client: get_campaign_run.sync_detailed(run_id, client=client, **params),
        )

    def create_verification_outbound(self, body: VerificationOutboundBody) -> VerificationAccepted:
        return self._call_resource_sync(
            "create_verification_outbound",
            lambda client: create_verification_outbound.sync_detailed(client=client, body=body),
            repeat_request=False,
        )

    def create_verification_inbound(self, body: VerificationInboundBody) -> VerificationAccepted:
        return self._call_resource_sync(
            "create_verification_inbound",
            lambda client: create_verification_inbound.sync_detailed(client=client, body=body),
            repeat_request=False,
        )

    def list_verification_runs(self, **params: Any) -> VerificationRunList:
        return self._call_resource_sync(
            "list_verification_runs",
            lambda client: list_verification_runs.sync_detailed(client=client, **params),
        )

    def get_verification_run(self, run_id: str | UUID, **params: Any) -> VerificationRun:
        parsed_id = run_id if isinstance(run_id, UUID) else UUID(run_id)
        return self._call_resource_sync(
            "get_verification_run",
            lambda client: get_verification_run.sync_detailed(parsed_id, client=client, **params),
        )

    def close(self) -> None:
        httpx_client = self._authenticated._client
        if httpx_client is not None:
            httpx_client.close()
        if self._token_manager is not None:
            self._token_manager.close()

    def __enter__(self) -> Client:
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def _call_resource_sync(self, method_name: str, invoke: Any, *, repeat_request: bool = True) -> Any:
        attempt = 0
        while True:
            attempt += 1
            token = self._access_token_sync()
            self._inject_credential_sync(token)
            snapshot = self._request_snapshot(method_name)
            self._hooks.emit_request(snapshot)
            start = time.time()
            try:
                response = invoke(self._authenticated)
            except httpx2.TransportError as exc:
                err = errors.NetworkError(exc)
                self._hooks.emit_error(err, snapshot)
                if not repeat_request or not self._retry.should_retry(err, attempt):
                    raise err from exc
                time.sleep(self._retry.next_delay(err, attempt))
                continue
            elapsed_ms = (time.time() - start) * 1000.0
            self._emit_response(response, elapsed_ms)
            if 200 <= int(response.status_code) < 300:
                return response.parsed
            err = errors.classify_http_error(self._to_httpx_response(response), "api")
            self._hooks.emit_error(err, snapshot)
            if not repeat_request or not self._retry.should_retry(err, attempt):
                raise err
            time.sleep(self._retry.next_delay(err, attempt))

    def _access_token_sync(self) -> str:
        if self._client_token is not None:
            return self._client_token
        if self._token_manager is None:
            raise ValueError("OAuth client has no token manager.")
        return self._token_manager.get_access_token()

    def _inject_credential_sync(self, token: str) -> None:
        header_name, header_value = self._credential_header(token)
        client = self._authenticated.get_httpx_client()
        client.headers[header_name] = header_value
        self._authenticated._headers[header_name] = header_value


class AsyncClient(_ClientBase):
    """Asynchronous client for the TruAgents public API."""

    async def list_unsubscribe_groups(self, **params: Any) -> UnsubscribeGroupsResponse:
        return await self._call_resource_async(
            "list_unsubscribe_groups",
            lambda client: list_unsubscribe_groups.asyncio_detailed(client=client, **params),
        )

    async def list_email_unsubscribes(self, **params: Any) -> EmailUnsubscribeListResponse:
        return await self._call_resource_async(
            "list_email_unsubscribes",
            lambda client: list_email_unsubscribes.asyncio_detailed(client=client, **params),
        )

    async def add_email_unsubscribes(self, batch: EmailUnsubscribeBatchRequest) -> EmailUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "add_email_unsubscribes",
            lambda client: add_email_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def remove_email_unsubscribes(self, batch: EmailUnsubscribeBatchRequest) -> EmailUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "remove_email_unsubscribes",
            lambda client: remove_email_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def list_sms_unsubscribes(self, **params: Any) -> PhoneUnsubscribeListResponse:
        return await self._call_resource_async(
            "list_sms_unsubscribes",
            lambda client: list_sms_unsubscribes.asyncio_detailed(client=client, **params),
        )

    async def add_sms_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "add_sms_unsubscribes",
            lambda client: add_sms_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def remove_sms_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "remove_sms_unsubscribes",
            lambda client: remove_sms_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def list_voice_unsubscribes(self, **params: Any) -> PhoneUnsubscribeListResponse:
        return await self._call_resource_async(
            "list_voice_unsubscribes",
            lambda client: list_phone_unsubscribes.asyncio_detailed(client=client, **params),
        )

    async def add_voice_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "add_voice_unsubscribes",
            lambda client: add_phone_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def remove_voice_unsubscribes(self, batch: PhoneUnsubscribeBatchRequest) -> PhoneUnsubscribeBatchResponse:
        return await self._call_resource_async(
            "remove_voice_unsubscribes",
            lambda client: remove_phone_unsubscribes.asyncio_detailed(client=client, body=batch),
        )

    async def upsert_contacts(self, batch: ContactsBatchRequest) -> ContactsBatchResponse:
        return await self._call_resource_async(
            "upsert_contacts",
            lambda client: upsert_contacts.asyncio_detailed(client=client, body=batch),
            repeat_request=False,
        )

    async def create_campaign_trigger(self, body: CampaignRunAddRequest) -> CampaignTriggerResponse:
        return await self._call_resource_async(
            "create_campaign_trigger",
            lambda client: create_campaign_trigger.asyncio_detailed(client=client, body=body),
            repeat_request=False,
        )

    async def launch_campaign_run(self, body: CampaignLaunchBody) -> CampaignLaunchResponse:
        return await self._call_resource_async(
            "launch_campaign_run",
            lambda client: launch_campaign_run.asyncio_detailed(client=client, body=body),
            repeat_request=False,
        )

    async def list_campaign_runs(self, **params: Any) -> CampaignRunList:
        return await self._call_resource_async(
            "list_campaign_runs",
            lambda client: list_campaign_runs.asyncio_detailed(client=client, **params),
        )

    async def get_campaign_run(self, run_id: str, **params: Any) -> CampaignRunMetadata:
        return await self._call_resource_async(
            "get_campaign_run",
            lambda client: get_campaign_run.asyncio_detailed(run_id, client=client, **params),
        )

    async def create_verification_outbound(self, body: VerificationOutboundBody) -> VerificationAccepted:
        return await self._call_resource_async(
            "create_verification_outbound",
            lambda client: create_verification_outbound.asyncio_detailed(client=client, body=body),
            repeat_request=False,
        )

    async def create_verification_inbound(self, body: VerificationInboundBody) -> VerificationAccepted:
        return await self._call_resource_async(
            "create_verification_inbound",
            lambda client: create_verification_inbound.asyncio_detailed(client=client, body=body),
            repeat_request=False,
        )

    async def list_verification_runs(self, **params: Any) -> VerificationRunList:
        return await self._call_resource_async(
            "list_verification_runs",
            lambda client: list_verification_runs.asyncio_detailed(client=client, **params),
        )

    async def get_verification_run(self, run_id: str | UUID, **params: Any) -> VerificationRun:
        parsed_id = run_id if isinstance(run_id, UUID) else UUID(run_id)
        return await self._call_resource_async(
            "get_verification_run",
            lambda client: get_verification_run.asyncio_detailed(parsed_id, client=client, **params),
        )

    async def aclose(self) -> None:
        httpx_client = self._authenticated._async_client
        if httpx_client is not None:
            await httpx_client.aclose()
        if self._token_manager is not None:
            await self._token_manager.aclose()

    async def __aenter__(self) -> AsyncClient:
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.aclose()

    async def _call_resource_async(self, method_name: str, invoke: Any, *, repeat_request: bool = True) -> Any:
        attempt = 0
        while True:
            attempt += 1
            token = await self._access_token_async()
            self._inject_credential_async(token)
            snapshot = self._request_snapshot(method_name)
            self._hooks.emit_request(snapshot)
            start = time.time()
            try:
                response = await invoke(self._authenticated)
            except httpx2.TransportError as exc:
                err = errors.NetworkError(exc)
                self._hooks.emit_error(err, snapshot)
                if not repeat_request or not self._retry.should_retry(err, attempt):
                    raise err from exc
                await asyncio.sleep(self._retry.next_delay(err, attempt))
                continue
            elapsed_ms = (time.time() - start) * 1000.0
            self._emit_response(response, elapsed_ms)
            if 200 <= int(response.status_code) < 300:
                return response.parsed
            err = errors.classify_http_error(self._to_httpx_response(response), "api")
            self._hooks.emit_error(err, snapshot)
            if not repeat_request or not self._retry.should_retry(err, attempt):
                raise err
            await asyncio.sleep(self._retry.next_delay(err, attempt))

    async def _access_token_async(self) -> str:
        if self._client_token is not None:
            return self._client_token
        if self._token_manager is None:
            raise ValueError("OAuth client has no token manager.")
        return await self._token_manager.get_access_token_async()

    def _inject_credential_async(self, token: str) -> None:
        header_name, header_value = self._credential_header(token)
        client = self._authenticated.get_async_httpx_client()
        client.headers[header_name] = header_value
        self._authenticated._headers[header_name] = header_value
