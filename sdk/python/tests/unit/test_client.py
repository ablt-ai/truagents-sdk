from __future__ import annotations

import json
from collections.abc import AsyncIterator, Awaitable, Callable
from typing import Any
from unittest.mock import AsyncMock, patch

import httpx
import pytest
import respx

from truagents import AsyncClient, CampaignRunAddRequest, Client, errors
from truagents.generated.models import (
    CampaignLaunchImmediateRequest,
    CampaignLaunchImmediateRequestType,
    CampaignLaunchResponse,
    CampaignLaunchScheduleRequest,
    CampaignLaunchScheduleRequestType,
    CampaignRunList,
    CampaignRunMetadata,
    CampaignTriggerResponse,
    ContactItem,
    ContactsBatchRequest,
    ContactsBatchResponse,
)
from truagents.generated.models.email_unsubscribe_batch_request import (
    EmailUnsubscribeBatchRequest,
)
from truagents.generated.models.email_unsubscribe_item import EmailUnsubscribeItem
from truagents.generated.models.phone_unsubscribe_batch_request import (
    PhoneUnsubscribeBatchRequest,
)
from truagents.generated.models.phone_unsubscribe_item import PhoneUnsubscribeItem
from truagents.generated.models.verification_email_initial_case import VerificationEmailInitialCase
from truagents.generated.models.verification_email_outbound_case import VerificationEmailOutboundCase
from truagents.generated.models.verification_email_received import VerificationEmailReceived
from truagents.generated.models.verification_email_received_channel import VerificationEmailReceivedChannel
from truagents.generated.models.verification_email_received_type import VerificationEmailReceivedType
from truagents.generated.models.verification_inbound_request_type_0 import VerificationInboundRequestType0
from truagents.generated.models.verification_inbound_request_type_0_channel import (
    VerificationInboundRequestType0Channel,
)
from truagents.generated.models.verification_outbound_request_type_0 import VerificationOutboundRequestType0
from truagents.generated.models.verification_outbound_request_type_0_channel import (
    VerificationOutboundRequestType0Channel,
)
from truagents.generated.types import UNSET
from truagents.observability import Hooks, Request, Response
from truagents.retry import DEFAULT_RETRY_POLICY, RetryPolicy

BASE_URL = "https://api.dev-truagents.com"


def _token_body(access_token: str = "AT-1", expires_in: int = 3600) -> dict:
    return {
        "access_token": access_token,
        "refresh_token": "R1",
        "token_type": "Bearer",
        "expires_in": expires_in,
    }


def _list_email_body() -> dict:
    return {
        "group_id": "ug_ckxyz123",
        "data": [],
        "next_cursor": None,
        "has_more": False,
    }


def _batch_response_body() -> dict:
    return {"group_id": "ug_ckxyz123", "processed": 0, "updated": []}


def _groups_body() -> dict:
    return {"data": []}


def _email_batch() -> EmailUnsubscribeBatchRequest:
    return EmailUnsubscribeBatchRequest(items=[EmailUnsubscribeItem(email="john@example.com")])


def _phone_batch() -> PhoneUnsubscribeBatchRequest:
    return PhoneUnsubscribeBatchRequest(items=[PhoneUnsubscribeItem(phone="+15551234567")])


class TestBearerAndUserAgent:
    @respx.mock
    def test_bearer_header_present_on_api_request(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            client.list_email_unsubscribes()
        assert api.called
        auth = api.calls[0].request.headers["Authorization"]
        assert auth == "Bearer SECRET-TOKEN"

    @respx.mock
    def test_user_agent_header_present(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            client.list_email_unsubscribes()
        ua = api.calls[0].request.headers["User-Agent"]
        assert ua.startswith("TruAgents-Python-SDK/")


class TestSyncRetry:
    @respx.mock
    def test_retries_5xx_and_succeeds(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.Response(500, text="boom"),
                httpx.Response(500, text="boom"),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        with patch("truagents.client.time.sleep") as sleep_mock:
            with Client("cid", "sec", base_url=BASE_URL) as client:
                client.list_email_unsubscribes()
        assert api.call_count == 3
        assert sleep_mock.call_count == 2

    @respx.mock
    def test_retry_after_honoured(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.Response(
                    429,
                    headers={"Retry-After": "3.5"},
                    json={"error": "rate_limited"},
                ),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        with patch("truagents.client.time.sleep") as sleep_mock:
            with Client("cid", "sec", base_url=BASE_URL) as client:
                client.list_email_unsubscribes()
        sleep_mock.assert_called_once_with(3.5)

    @respx.mock
    def test_retry_after_capped(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.Response(
                    429,
                    headers={"Retry-After": "120"},
                    json={"error": "rate_limited"},
                ),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        policy = RetryPolicy(retry_after_cap=60.0)
        with patch("truagents.client.time.sleep") as sleep_mock:
            with Client("cid", "sec", base_url=BASE_URL, retry=policy) as client:
                client.list_email_unsubscribes()
        sleep_mock.assert_called_once_with(60.0)

    @respx.mock
    def test_no_retry_on_400(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(400, json={"error": "bad", "message": "no"})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            with pytest.raises(errors.InvalidRequest):
                client.list_email_unsubscribes()
        assert api.call_count == 1

    @respx.mock
    def test_token_expired_not_auto_remedied(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(401, json={"error": "token_expired"})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            with pytest.raises(errors.TokenExpired):
                client.list_email_unsubscribes()
        assert api.call_count == 1


class TestSyncHooks:
    @respx.mock
    def test_hooks_fire_around_api_call(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        api_requests: list[Request] = []
        api_responses: list[tuple[Response, float]] = []
        hooks = Hooks(
            on_request=api_requests.append,
            on_response=lambda r, e: api_responses.append((r, e)),
        )
        with Client("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            client.list_email_unsubscribes()
        api_method_events = [r for r in api_requests if r.method == "list_email_unsubscribes"]
        api_response_events = [r for r in api_responses if r[0].status_code == 200]
        assert len(api_method_events) == 1
        assert api_method_events[0].headers["Authorization"] == "<redacted>"
        assert len(api_response_events) >= 1

    @respx.mock
    def test_on_error_fires_on_4xx(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(return_value=httpx.Response(400, json={"error": "bad"}))
        seen: list[tuple[Exception, Request]] = []
        hooks = Hooks(on_error=lambda exc, req: seen.append((exc, req)))
        with Client("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            with pytest.raises(errors.InvalidRequest):
                client.list_email_unsubscribes()
        assert any(isinstance(exc, errors.InvalidRequest) for exc, _ in seen)


class TestContextManager:
    @respx.mock
    def test_close_closes_httpx_client(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        client = Client("cid", "sec", base_url=BASE_URL)
        client.list_email_unsubscribes()
        underlying = client._authenticated._client
        assert underlying is not None
        client.close()
        assert underlying.is_closed


class TestAsyncClient:
    @respx.mock
    async def test_bearer_and_ua_headers_present(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("A-TOK")))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        async with AsyncClient("cid", "sec", base_url=BASE_URL) as client:
            await client.list_email_unsubscribes()
        assert api.calls[0].request.headers["Authorization"] == "Bearer A-TOK"
        assert api.calls[0].request.headers["User-Agent"].startswith("TruAgents-Python-SDK/")

    @respx.mock
    async def test_retries_5xx_with_asyncio_sleep_mocked(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.Response(500, text="boom"),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        with patch("truagents.client.asyncio.sleep", new_callable=AsyncMock) as sleep_mock:
            async with AsyncClient("cid", "sec", base_url=BASE_URL) as client:
                await client.list_email_unsubscribes()
        assert api.call_count == 2
        assert sleep_mock.await_count == 1

    @respx.mock
    async def test_retry_after_honoured_async(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.Response(
                    429,
                    headers={"Retry-After": "2.0"},
                    json={"error": "rate_limited"},
                ),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        with patch("truagents.client.asyncio.sleep", new_callable=AsyncMock) as sleep_mock:
            async with AsyncClient("cid", "sec", base_url=BASE_URL) as client:
                await client.list_email_unsubscribes()
        sleep_mock.assert_awaited_once_with(2.0)

    @respx.mock
    async def test_no_retry_on_400(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(400, json={"error": "bad"})
        )
        async with AsyncClient("cid", "sec", base_url=BASE_URL) as client:
            with pytest.raises(errors.InvalidRequest):
                await client.list_email_unsubscribes()
        assert api.call_count == 1

    @respx.mock
    async def test_hooks_fire_around_async_call(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        api_requests: list[Request] = []
        hooks = Hooks(on_request=api_requests.append)
        async with AsyncClient("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            await client.list_email_unsubscribes()
        assert any(r.method == "list_email_unsubscribes" for r in api_requests)

    @respx.mock
    async def test_aclose_closes_async_client(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        client = AsyncClient("cid", "sec", base_url=BASE_URL)
        await client.list_email_unsubscribes()
        underlying = client._authenticated._async_client
        assert underlying is not None
        await client.aclose()
        assert underlying.is_closed


_ADD_REMOVE_CASES = [
    ("add_email_unsubscribes", "/api/v1/unsubscribe/email/add", _email_batch),
    ("remove_email_unsubscribes", "/api/v1/unsubscribe/email/remove", _email_batch),
    ("add_sms_unsubscribes", "/api/v1/unsubscribe/sms/add", _phone_batch),
    ("remove_sms_unsubscribes", "/api/v1/unsubscribe/sms/remove", _phone_batch),
    ("add_voice_unsubscribes", "/api/v1/unsubscribe/phone/add", _phone_batch),
    ("remove_voice_unsubscribes", "/api/v1/unsubscribe/phone/remove", _phone_batch),
]


class TestAddRemoveSync:
    @pytest.mark.parametrize(("method_name", "path", "batch"), _ADD_REMOVE_CASES)
    @respx.mock
    def test_add_remove_happy_path(self, method_name, path, batch):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.post(f"{BASE_URL}{path}").mock(return_value=httpx.Response(200, json=_batch_response_body()))
        seen: list[Request] = []
        hooks = Hooks(on_request=seen.append)
        with Client("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            result = getattr(client, method_name)(batch())
        assert api.called
        assert result.group_id == "ug_ckxyz123"
        assert api.calls[0].request.headers["Authorization"] == "Bearer SECRET-TOKEN"
        assert api.calls[0].request.headers["User-Agent"].startswith("TruAgents-Python-SDK/")
        assert any(r.method == method_name for r in seen)


class TestAddRemoveAsync:
    @pytest.mark.parametrize(("method_name", "path", "batch"), _ADD_REMOVE_CASES)
    @respx.mock
    async def test_add_remove_happy_path(self, method_name, path, batch):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.post(f"{BASE_URL}{path}").mock(return_value=httpx.Response(200, json=_batch_response_body()))
        seen: list[Request] = []
        hooks = Hooks(on_request=seen.append)
        async with AsyncClient("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            result = await getattr(client, method_name)(batch())
        assert api.called
        assert result.group_id == "ug_ckxyz123"
        assert api.calls[0].request.headers["Authorization"] == "Bearer SECRET-TOKEN"
        assert api.calls[0].request.headers["User-Agent"].startswith("TruAgents-Python-SDK/")
        assert any(r.method == method_name for r in seen)


class TestListUnsubscribeGroups:
    @respx.mock
    def test_list_groups_sync(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe-groups").mock(
            return_value=httpx.Response(200, json=_groups_body())
        )
        seen: list[Request] = []
        hooks = Hooks(on_request=seen.append)
        with Client("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            result = client.list_unsubscribe_groups()
        assert api.called
        assert result.data == []
        assert api.calls[0].request.headers["Authorization"] == "Bearer SECRET-TOKEN"
        assert api.calls[0].request.headers["User-Agent"].startswith("TruAgents-Python-SDK/")
        assert any(r.method == "list_unsubscribe_groups" for r in seen)

    @respx.mock
    async def test_list_groups_async(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe-groups").mock(
            return_value=httpx.Response(200, json=_groups_body())
        )
        seen: list[Request] = []
        hooks = Hooks(on_request=seen.append)
        async with AsyncClient("cid", "sec", base_url=BASE_URL, hooks=hooks) as client:
            result = await client.list_unsubscribe_groups()
        assert api.called
        assert result.data == []
        assert api.calls[0].request.headers["Authorization"] == "Bearer SECRET-TOKEN"
        assert any(r.method == "list_unsubscribe_groups" for r in seen)


class TestTransportErrorRetry:
    @respx.mock
    def test_transport_error_retries_then_succeeds(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            side_effect=[
                httpx.ConnectError("dns"),
                httpx.Response(200, json=_list_email_body()),
            ]
        )
        with patch("truagents.client.time.sleep") as sleep_mock:
            with Client("cid", "sec", base_url=BASE_URL) as client:
                client.list_email_unsubscribes()
        assert api.call_count == 2
        sleep_mock.assert_called_once()

    @respx.mock
    def test_transport_error_exhausts_and_raises(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(side_effect=httpx.ConnectError("dns"))
        with patch("truagents.client.time.sleep"):
            with Client("cid", "sec", base_url=BASE_URL) as client:
                with pytest.raises(errors.NetworkError):
                    client.list_email_unsubscribes()
        assert api.call_count == DEFAULT_RETRY_POLICY.max_attempts


_RUN_ID = "7c2d1b3f-5e40-4b22-8d31-2f6e8b9cad12"


def _outbound_body() -> VerificationOutboundRequestType0:
    return VerificationOutboundRequestType0(
        channel=VerificationOutboundRequestType0Channel.EMAIL,
        instructions=["Write a short introduction."],
        cases=[VerificationEmailOutboundCase(name="Avery Chen", email="avery.chen@example.com")],
    )


def _inbound_body() -> VerificationInboundRequestType0:
    return VerificationInboundRequestType0(
        channel=VerificationInboundRequestType0Channel.EMAIL,
        campaign_id="campaign_example",
        instructions=["Reply helpfully."],
        cases=[
            VerificationEmailInitialCase(
                name="Avery Chen",
                email="avery.chen@example.com",
                received=VerificationEmailReceived(
                    id="msg_in",
                    timestamp="2026-03-03T15:04:05Z",
                    channel=VerificationEmailReceivedChannel.EMAIL,
                    type_=VerificationEmailReceivedType.INBOUND,
                    content="Thursday works.",
                ),
            )
        ],
    )


class TestVerification:
    @respx.mock
    def test_create_outbound_returns_pending_id(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body("SECRET-TOKEN")))
        api = respx.post(f"{BASE_URL}/api/v1/verification/outbound").mock(
            return_value=httpx.Response(202, json={"id": _RUN_ID, "status": "pending"})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            result = client.create_verification_outbound(_outbound_body())
        assert api.called
        assert str(result.id) == _RUN_ID
        assert result.status == "pending"
        assert api.calls[0].request.headers["Authorization"] == "Bearer SECRET-TOKEN"

    @respx.mock
    async def test_create_inbound_returns_pending_id(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.post(f"{BASE_URL}/api/v1/verification/inbound").mock(
            return_value=httpx.Response(202, json={"id": _RUN_ID, "status": "pending"})
        )
        async with AsyncClient("cid", "sec", base_url=BASE_URL) as client:
            result = await client.create_verification_inbound(_inbound_body())
        assert api.called
        assert str(result.id) == _RUN_ID

    @respx.mock
    def test_list_runs(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/verification/runs").mock(
            return_value=httpx.Response(200, json={"runs": []})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            result = client.list_verification_runs()
        assert api.called
        assert result.runs == []

    @respx.mock
    def test_get_run_pending(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/verification/runs/{_RUN_ID}").mock(
            return_value=httpx.Response(200, json={"status": "pending"})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            result = client.get_verification_run(_RUN_ID)
        assert api.called
        assert result.status == "pending"

    @respx.mock
    def test_create_does_not_retry_transport_errors(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.post(f"{BASE_URL}/api/v1/verification/outbound").mock(side_effect=httpx.ConnectError("reset"))
        with Client("cid", "sec", base_url=BASE_URL) as client:
            with pytest.raises(errors.NetworkError):
                client.create_verification_outbound(_outbound_body())
        assert api.call_count == 1

    @respx.mock
    def test_create_does_not_retry_server_error(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.post(f"{BASE_URL}/api/v1/verification/outbound").mock(
            return_value=httpx.Response(500, json={"error": "server_error"})
        )
        with Client("cid", "sec", base_url=BASE_URL) as client:
            with pytest.raises(errors.ServerError):
                client.create_verification_outbound(_outbound_body())
        assert api.call_count == 1

    @respx.mock
    def test_list_retries_transport_errors(self):
        respx.post(f"{BASE_URL}/oauth/token").mock(return_value=httpx.Response(200, json=_token_body()))
        api = respx.get(f"{BASE_URL}/api/v1/verification/runs").mock(
            side_effect=[
                httpx.ConnectError("reset"),
                httpx.Response(200, json={"runs": []}),
            ]
        )
        with patch("truagents.client.time.sleep"):
            with Client("cid", "sec", base_url=BASE_URL) as client:
                result = client.list_verification_runs()
        assert api.call_count == 2
        assert result.runs == []


_CONTACTS_URL = f"{BASE_URL}/api/v1/contacts/add"
_RUNS_URL = f"{BASE_URL}/api/v1/campaigns/runs"
_CAMPAIGN_RUN = {
    "id": "run_example",
    "type": "trigger",
    "channel": "email",
    "status": "scheduled",
    "campaign_id": None,
    "send_at": None,
    "created_at": "2026-03-01T15:04:05Z",
    "contact_count": 1,
}
_TRIGGER = CampaignRunAddRequest(campaign_id="welcome", email="avery@example.com", org_slug="west")
_BATCH = ContactsBatchRequest(
    items=[ContactItem(phone="+15551234567"), ContactItem(email="avery@example.com", phone="+15551234568")],
    org_slug="west",
)
_Call = Callable[..., Awaitable[Any]]


class TestContactsAndCampaigns:
    def test_trigger_request_required_keys(self) -> None:
        assert CampaignRunAddRequest.__required_keys__ == {"campaign_id"}

    @pytest.fixture(params=["sync", "async"])
    async def call(self, request: pytest.FixtureRequest) -> AsyncIterator[_Call]:
        async def invoke(method: str, *args: Any, **kwargs: Any) -> Any:
            result = getattr(client, method)(*args, **kwargs)
            return await result if isinstance(client, AsyncClient) else result

        with respx.mock, patch("truagents.client.time.sleep"), patch("truagents.client.asyncio.sleep"):
            if request.param == "sync":
                respx.post(f"{BASE_URL}/oauth/token").respond(200, json=_token_body())
                with Client("cid", "sec", base_url=BASE_URL) as client:
                    yield invoke
                header, value, absent = "Authorization", "Bearer AT-1", "Token"
            else:
                async with AsyncClient(client_token="tru_ct_test", base_url=BASE_URL) as client:
                    yield invoke
                header, value, absent = "Token", "tru_ct_test", "Authorization"
            for exchange in respx.calls:
                if exchange.request.url.path.startswith("/api/"):
                    assert exchange.request.headers[header] == value
                    assert absent not in exchange.request.headers

    async def test_upsert_contacts(self, call: _Call) -> None:
        conflict = {"email": "avery@example.com", "phone": "+15551234568"}
        skipped = {
            "contact": conflict,
            "reason": "conflict",
            "conflicting_contacts": {"email_match": {"id": "contact_a"}},
        }
        api = respx.post(_CONTACTS_URL).respond(
            200, json={"error": "", "processed_count": 1, "skipped_count": 1, "skipped": [skipped]}
        )
        result = await call("upsert_contacts", _BATCH)
        req = api.calls[0].request
        assert not req.url.query
        assert json.loads(req.content) == {"org_slug": "west", "items": [{"phone": "+15551234567"}, conflict]}
        assert isinstance(result, ContactsBatchResponse)
        assert (result.error, result.processed_count, result.skipped_count) == ("", 1, 1)
        assert result.skipped[0].to_dict() == skipped

    async def test_trigger(self, call: _Call) -> None:
        api = respx.post(f"{_RUNS_URL}/trigger").respond(200, json={"id": "run_example", "status": "scheduled"})
        result = await call("create_campaign_trigger", _TRIGGER)
        req = api.calls[0].request
        assert not req.url.query
        assert json.loads(req.content) == {"campaign_id": "welcome", "email": "avery@example.com", "org_slug": "west"}
        assert result == CampaignTriggerResponse(id="run_example", status="scheduled")

    @pytest.mark.parametrize("kind", ["run", "test_run", "schedule"])
    async def test_launch(self, call: _Call, kind: str) -> None:
        api = respx.post(f"{_RUNS_URL}/add").respond(200, json={"id": "run_example", "status": "rag"})
        fields = {"campaign_id": "welcome", "org_slug": "west", "segment_id": "segment_a"}
        expected = {**fields, "type": kind}
        if kind == "schedule":
            expected["send_at"] = "2099-06-01T09:00:00Z"
            body = CampaignLaunchScheduleRequest(
                **fields, type_=CampaignLaunchScheduleRequestType.SCHEDULE, send_at=expected["send_at"]
            )
        else:
            body = CampaignLaunchImmediateRequest(**fields, type_=CampaignLaunchImmediateRequestType(kind))
        result = await call("launch_campaign_run", body)
        req = api.calls[0].request
        assert not req.url.query
        assert json.loads(req.content) == expected
        assert result == CampaignLaunchResponse(id="run_example", status="rag")

    @pytest.mark.parametrize(
        ("method", "url", "body"),
        [
            ("upsert_contacts", _CONTACTS_URL, _BATCH),
            ("create_campaign_trigger", f"{_RUNS_URL}/trigger", _TRIGGER),
            (
                "launch_campaign_run",
                f"{_RUNS_URL}/add",
                CampaignLaunchImmediateRequest(campaign_id="welcome", type_=CampaignLaunchImmediateRequestType.RUN),
            ),
        ],
    )
    @pytest.mark.parametrize(
        ("failure", "error"),
        [
            (httpx.ReadTimeout("timeout"), errors.NetworkError),
            (httpx.Response(400, json={"error": "invalid_request"}), errors.InvalidRequest),
            (httpx.Response(429, json={"error": "rate_limited"}), errors.RateLimited),
            (httpx.Response(500, json={"error": "server_error"}), errors.ServerError),
        ],
    )
    async def test_write_never_replayed(
        self, call: _Call, method: str, url: str, body: Any, failure: httpx.Response | Exception, error: type[Exception]
    ) -> None:
        api = respx.post(url).mock(side_effect=[failure])
        with pytest.raises(error):
            await call(method, body)
        assert api.call_count == 1

    async def test_list_retries_and_paginates_explicitly(self, call: _Call) -> None:
        api = respx.get(_RUNS_URL).mock(
            side_effect=[
                httpx.ConnectError("reset"),
                httpx.Response(200, json={"runs": [_CAMPAIGN_RUN], "next_cursor": "page+2"}),
                httpx.Response(200, json={"runs": []}),
            ]
        )
        first = await call("list_campaign_runs", org_slug="west", limit=1)
        assert api.call_count == 2
        assert isinstance(first, CampaignRunList)
        assert first.runs[0].id == "run_example"
        assert first.next_cursor == "page+2"
        last = await call("list_campaign_runs", org_slug="west", limit=1, cursor=first.next_cursor)
        assert last.next_cursor is UNSET
        params = {"org_slug": "west", "limit": "1"}
        assert [dict(c.request.url.params) for c in api.calls] == [params, params, {**params, "cursor": "page+2"}]
        assert all(not c.request.content for c in api.calls)

    async def test_detail_retries_and_preserves_opaque_id(self, call: _Call) -> None:
        api = respx.get(f"{_RUNS_URL}/run_example").mock(
            side_effect=[httpx.Response(500, json={"error": "server_error"}), httpx.Response(200, json=_CAMPAIGN_RUN)]
        )
        run = await call("get_campaign_run", "run_example", org_slug="west")
        assert isinstance(run, CampaignRunMetadata)
        assert run.id == "run_example" and run.contact_count == 1
        assert run.campaign_id is None and run.send_at is None
        assert api.call_count == 2
        for exchange in api.calls:
            assert dict(exchange.request.url.params) == {"org_slug": "west"}
            assert not exchange.request.content

    async def test_missing_run(self, call: _Call) -> None:
        api = respx.get(f"{_RUNS_URL}/missing").respond(404, json={"error": "not found"})
        with pytest.raises(errors.NotFound):
            await call("get_campaign_run", "missing")
        assert api.call_count == 1


class TestClientToken:
    @respx.mock
    def test_sends_token_header_and_skips_oauth(self):
        api = respx.get(f"{BASE_URL}/api/v1/unsubscribe/email").mock(
            return_value=httpx.Response(200, json=_list_email_body())
        )
        seen: list[Request] = []
        hooks = Hooks(on_request=seen.append)
        with Client(client_token="tru_ct_secret_value", base_url=BASE_URL, hooks=hooks) as client:
            client.list_email_unsubscribes()
        assert api.calls[0].request.headers["Token"] == "tru_ct_secret_value"
        assert "Authorization" not in api.calls[0].request.headers
        assert seen[0].headers["Token"] == "<redacted>"

    @respx.mock
    async def test_async_sends_token_header(self):
        api = respx.get(f"{BASE_URL}/api/v1/verification/runs").mock(
            return_value=httpx.Response(200, json={"runs": []})
        )
        async with AsyncClient(client_token="tru_ct_secret_value", base_url=BASE_URL) as client:
            result = await client.list_verification_runs()
        assert api.calls[0].request.headers["Token"] == "tru_ct_secret_value"
        assert result.runs == []

    def test_rejects_mixed_credentials(self):
        with pytest.raises(ValueError):
            Client("cid", "sec", client_token="tru_ct_secret_value")

    def test_rejects_missing_credentials(self):
        with pytest.raises(ValueError):
            Client()
