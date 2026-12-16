from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_verification_runs_direction import ListVerificationRunsDirection
from ...models.list_verification_runs_response_400 import (
    ListVerificationRunsResponse400,
)
from ...models.list_verification_runs_response_401 import (
    ListVerificationRunsResponse401,
)
from ...models.list_verification_runs_response_403 import (
    ListVerificationRunsResponse403,
)
from ...models.list_verification_runs_response_500 import (
    ListVerificationRunsResponse500,
)
from ...models.list_verification_runs_status import ListVerificationRunsStatus
from ...models.verification_run_list import VerificationRunList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    org_slug: str | Unset = UNSET,
    status: ListVerificationRunsStatus | Unset = UNSET,
    direction: ListVerificationRunsDirection | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org_slug"] = org_slug

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction.value

    params["direction"] = json_direction

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/verification/runs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
    | None
):
    if response.status_code == 200:
        response_200 = VerificationRunList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ListVerificationRunsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListVerificationRunsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListVerificationRunsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ListVerificationRunsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    status: ListVerificationRunsStatus | Unset = UNSET,
    direction: ListVerificationRunsDirection | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
]:
    """List verification runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. Filter with `status` and `direction`. `limit` is 1–100 and defaults to 50;
    out-of-range values are `400 invalid_request`, not a silent cap. Send each query key once and do not
    send a body. Requires `verification:read`, which does not grant `verification:run`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        status (ListVerificationRunsStatus | Unset):
        direction (ListVerificationRunsDirection | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListVerificationRunsResponse400 | ListVerificationRunsResponse401 | ListVerificationRunsResponse403 | ListVerificationRunsResponse500 | VerificationRunList]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
        status=status,
        direction=direction,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    status: ListVerificationRunsStatus | Unset = UNSET,
    direction: ListVerificationRunsDirection | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> (
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
    | None
):
    """List verification runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. Filter with `status` and `direction`. `limit` is 1–100 and defaults to 50;
    out-of-range values are `400 invalid_request`, not a silent cap. Send each query key once and do not
    send a body. Requires `verification:read`, which does not grant `verification:run`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        status (ListVerificationRunsStatus | Unset):
        direction (ListVerificationRunsDirection | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListVerificationRunsResponse400 | ListVerificationRunsResponse401 | ListVerificationRunsResponse403 | ListVerificationRunsResponse500 | VerificationRunList
    """

    return sync_detailed(
        client=client,
        org_slug=org_slug,
        status=status,
        direction=direction,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    status: ListVerificationRunsStatus | Unset = UNSET,
    direction: ListVerificationRunsDirection | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
]:
    """List verification runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. Filter with `status` and `direction`. `limit` is 1–100 and defaults to 50;
    out-of-range values are `400 invalid_request`, not a silent cap. Send each query key once and do not
    send a body. Requires `verification:read`, which does not grant `verification:run`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        status (ListVerificationRunsStatus | Unset):
        direction (ListVerificationRunsDirection | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListVerificationRunsResponse400 | ListVerificationRunsResponse401 | ListVerificationRunsResponse403 | ListVerificationRunsResponse500 | VerificationRunList]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
        status=status,
        direction=direction,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    status: ListVerificationRunsStatus | Unset = UNSET,
    direction: ListVerificationRunsDirection | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> (
    ListVerificationRunsResponse400
    | ListVerificationRunsResponse401
    | ListVerificationRunsResponse403
    | ListVerificationRunsResponse500
    | VerificationRunList
    | None
):
    """List verification runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. Filter with `status` and `direction`. `limit` is 1–100 and defaults to 50;
    out-of-range values are `400 invalid_request`, not a silent cap. Send each query key once and do not
    send a body. Requires `verification:read`, which does not grant `verification:run`. Every response
    includes `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where
    this spec and that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        status (ListVerificationRunsStatus | Unset):
        direction (ListVerificationRunsDirection | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListVerificationRunsResponse400 | ListVerificationRunsResponse401 | ListVerificationRunsResponse403 | ListVerificationRunsResponse500 | VerificationRunList
    """

    return (
        await asyncio_detailed(
            client=client,
            org_slug=org_slug,
            status=status,
            direction=direction,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
