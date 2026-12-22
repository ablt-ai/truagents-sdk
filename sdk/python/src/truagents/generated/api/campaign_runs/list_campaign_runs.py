from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.campaign_run_list import CampaignRunList
from ...models.partner_error_response import PartnerErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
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
        "url": "/api/v1/campaigns/runs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CampaignRunList | PartnerErrorResponse | None:
    if response.status_code == 200:
        response_200 = CampaignRunList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PartnerErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PartnerErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PartnerErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = PartnerErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CampaignRunList | PartnerErrorResponse]:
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
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[CampaignRunList | PartnerErrorResponse]:
    """List campaign runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. `limit` is 1–100 and defaults to 50; out-of-range values are `400
    invalid_request`, not a silent cap. Send each query key once and do not send a body. Requires
    `campaign_runs:read`, which does not grant `campaign_runs:write`. Every response includes `Cache-
    Control: no-store`. See [Campaign runs API](/integrations/campaign-runs-api). Where this spec and
    that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignRunList | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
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
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> CampaignRunList | PartnerErrorResponse | None:
    """List campaign runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. `limit` is 1–100 and defaults to 50; out-of-range values are `400
    invalid_request`, not a silent cap. Send each query key once and do not send a body. Requires
    `campaign_runs:read`, which does not grant `campaign_runs:write`. Every response includes `Cache-
    Control: no-store`. See [Campaign runs API](/integrations/campaign-runs-api). Where this spec and
    that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignRunList | PartnerErrorResponse
    """

    return sync_detailed(
        client=client,
        org_slug=org_slug,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[CampaignRunList | PartnerErrorResponse]:
    """List campaign runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. `limit` is 1–100 and defaults to 50; out-of-range values are `400
    invalid_request`, not a silent cap. Send each query key once and do not send a body. Requires
    `campaign_runs:read`, which does not grant `campaign_runs:write`. Every response includes `Cache-
    Control: no-store`. See [Campaign runs API](/integrations/campaign-runs-api). Where this spec and
    that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignRunList | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        org_slug=org_slug,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> CampaignRunList | PartnerErrorResponse | None:
    """List campaign runs

     Returns run metadata only, newest first, then `id` descending. `created_at` is UTC. `next_cursor` is
    omitted on the last page. `limit` is 1–100 and defaults to 50; out-of-range values are `400
    invalid_request`, not a silent cap. Send each query key once and do not send a body. Requires
    `campaign_runs:read`, which does not grant `campaign_runs:write`. Every response includes `Cache-
    Control: no-store`. See [Campaign runs API](/integrations/campaign-runs-api). Where this spec and
    that page disagree, the page is authoritative.

    Args:
        org_slug (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignRunList | PartnerErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            org_slug=org_slug,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
