from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_verification_run_response_400 import GetVerificationRunResponse400
from ...models.get_verification_run_response_401 import GetVerificationRunResponse401
from ...models.get_verification_run_response_403 import GetVerificationRunResponse403
from ...models.get_verification_run_response_404 import GetVerificationRunResponse404
from ...models.get_verification_run_response_500 import GetVerificationRunResponse500
from ...models.verification_run_failed import VerificationRunFailed
from ...models.verification_run_pending import VerificationRunPending
from ...models.verification_run_running import VerificationRunRunning
from ...models.verification_run_success import VerificationRunSuccess
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org_slug"] = org_slug

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/verification/runs/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
    | None
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> (
            VerificationRunFailed
            | VerificationRunPending
            | VerificationRunRunning
            | VerificationRunSuccess
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_verification_run_detail_type_0 = (
                    VerificationRunPending.from_dict(data)
                )

                return componentsschemas_verification_run_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_verification_run_detail_type_1 = (
                    VerificationRunRunning.from_dict(data)
                )

                return componentsschemas_verification_run_detail_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_verification_run_detail_type_2 = (
                    VerificationRunFailed.from_dict(data)
                )

                return componentsschemas_verification_run_detail_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_verification_run_detail_type_3 = (
                VerificationRunSuccess.from_dict(data)
            )

            return componentsschemas_verification_run_detail_type_3

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetVerificationRunResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetVerificationRunResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetVerificationRunResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetVerificationRunResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = GetVerificationRunResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
]:
    """Read a verification run

     `pending` and `running` return `status` only. `failed` returns `status` and `error` (`budget_denied`
    or `preparation_failed`) and no results. `success` means the run finished, not that every result
    succeeded; the body adds `results` (possibly empty) and `next_cursor` when another page exists. Each
    result is `id`, `row_id`, `column_id`, `status`, and `outcome`. Email success outcome is `subject`
    and `body`; SMS success outcome is `body`; a failed result is `{"error":"preparation_failed"}` or
    `{"error":"generation_failed"}`. `status` or `direction` on this URL is `400 invalid_request`.
    `limit` matches the list (1–100, default 50) and pages results only after success. A missing run and
    a run in another organization are both `404 not_found`. Requires `verification:read`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        id (UUID):
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVerificationRunResponse400 | GetVerificationRunResponse401 | GetVerificationRunResponse403 | GetVerificationRunResponse404 | GetVerificationRunResponse500 | VerificationRunFailed | VerificationRunPending | VerificationRunRunning | VerificationRunSuccess]
    """

    kwargs = _get_kwargs(
        id=id,
        org_slug=org_slug,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> (
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
    | None
):
    """Read a verification run

     `pending` and `running` return `status` only. `failed` returns `status` and `error` (`budget_denied`
    or `preparation_failed`) and no results. `success` means the run finished, not that every result
    succeeded; the body adds `results` (possibly empty) and `next_cursor` when another page exists. Each
    result is `id`, `row_id`, `column_id`, `status`, and `outcome`. Email success outcome is `subject`
    and `body`; SMS success outcome is `body`; a failed result is `{"error":"preparation_failed"}` or
    `{"error":"generation_failed"}`. `status` or `direction` on this URL is `400 invalid_request`.
    `limit` matches the list (1–100, default 50) and pages results only after success. A missing run and
    a run in another organization are both `404 not_found`. Requires `verification:read`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        id (UUID):
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVerificationRunResponse400 | GetVerificationRunResponse401 | GetVerificationRunResponse403 | GetVerificationRunResponse404 | GetVerificationRunResponse500 | VerificationRunFailed | VerificationRunPending | VerificationRunRunning | VerificationRunSuccess
    """

    return sync_detailed(
        id=id,
        client=client,
        org_slug=org_slug,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
]:
    """Read a verification run

     `pending` and `running` return `status` only. `failed` returns `status` and `error` (`budget_denied`
    or `preparation_failed`) and no results. `success` means the run finished, not that every result
    succeeded; the body adds `results` (possibly empty) and `next_cursor` when another page exists. Each
    result is `id`, `row_id`, `column_id`, `status`, and `outcome`. Email success outcome is `subject`
    and `body`; SMS success outcome is `body`; a failed result is `{"error":"preparation_failed"}` or
    `{"error":"generation_failed"}`. `status` or `direction` on this URL is `400 invalid_request`.
    `limit` matches the list (1–100, default 50) and pages results only after success. A missing run and
    a run in another organization are both `404 not_found`. Requires `verification:read`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        id (UUID):
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVerificationRunResponse400 | GetVerificationRunResponse401 | GetVerificationRunResponse403 | GetVerificationRunResponse404 | GetVerificationRunResponse500 | VerificationRunFailed | VerificationRunPending | VerificationRunRunning | VerificationRunSuccess]
    """

    kwargs = _get_kwargs(
        id=id,
        org_slug=org_slug,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> (
    GetVerificationRunResponse400
    | GetVerificationRunResponse401
    | GetVerificationRunResponse403
    | GetVerificationRunResponse404
    | GetVerificationRunResponse500
    | VerificationRunFailed
    | VerificationRunPending
    | VerificationRunRunning
    | VerificationRunSuccess
    | None
):
    """Read a verification run

     `pending` and `running` return `status` only. `failed` returns `status` and `error` (`budget_denied`
    or `preparation_failed`) and no results. `success` means the run finished, not that every result
    succeeded; the body adds `results` (possibly empty) and `next_cursor` when another page exists. Each
    result is `id`, `row_id`, `column_id`, `status`, and `outcome`. Email success outcome is `subject`
    and `body`; SMS success outcome is `body`; a failed result is `{"error":"preparation_failed"}` or
    `{"error":"generation_failed"}`. `status` or `direction` on this URL is `400 invalid_request`.
    `limit` matches the list (1–100, default 50) and pages results only after success. A missing run and
    a run in another organization are both `404 not_found`. Requires `verification:read`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        id (UUID):
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVerificationRunResponse400 | GetVerificationRunResponse401 | GetVerificationRunResponse403 | GetVerificationRunResponse404 | GetVerificationRunResponse500 | VerificationRunFailed | VerificationRunPending | VerificationRunRunning | VerificationRunSuccess
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            org_slug=org_slug,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
