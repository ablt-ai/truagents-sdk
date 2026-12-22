from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.campaign_run_metadata import CampaignRunMetadata
from ...models.partner_error_response import PartnerErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    org_slug: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org_slug"] = org_slug

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/campaigns/runs/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CampaignRunMetadata | PartnerErrorResponse | None:
    if response.status_code == 200:
        response_200 = CampaignRunMetadata.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = PartnerErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = PartnerErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CampaignRunMetadata | PartnerErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
) -> Response[CampaignRunMetadata | PartnerErrorResponse]:
    """Read a campaign run

     Returns one run's metadata. A missing run and a run in another organization are both `404
    not_found`. Send each query key once and do not send a body. `limit` and `cursor` are not valid on
    this URL. Requires `campaign_runs:read`. Every response includes `Cache-Control: no-store`. See
    [Campaign runs API](/integrations/campaign-runs-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        id (str):
        org_slug (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignRunMetadata | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        org_slug=org_slug,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
) -> CampaignRunMetadata | PartnerErrorResponse | None:
    """Read a campaign run

     Returns one run's metadata. A missing run and a run in another organization are both `404
    not_found`. Send each query key once and do not send a body. `limit` and `cursor` are not valid on
    this URL. Requires `campaign_runs:read`. Every response includes `Cache-Control: no-store`. See
    [Campaign runs API](/integrations/campaign-runs-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        id (str):
        org_slug (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignRunMetadata | PartnerErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        org_slug=org_slug,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
) -> Response[CampaignRunMetadata | PartnerErrorResponse]:
    """Read a campaign run

     Returns one run's metadata. A missing run and a run in another organization are both `404
    not_found`. Send each query key once and do not send a body. `limit` and `cursor` are not valid on
    this URL. Requires `campaign_runs:read`. Every response includes `Cache-Control: no-store`. See
    [Campaign runs API](/integrations/campaign-runs-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        id (str):
        org_slug (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignRunMetadata | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        org_slug=org_slug,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    org_slug: str | Unset = UNSET,
) -> CampaignRunMetadata | PartnerErrorResponse | None:
    """Read a campaign run

     Returns one run's metadata. A missing run and a run in another organization are both `404
    not_found`. Send each query key once and do not send a body. `limit` and `cursor` are not valid on
    this URL. Requires `campaign_runs:read`. Every response includes `Cache-Control: no-store`. See
    [Campaign runs API](/integrations/campaign-runs-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        id (str):
        org_slug (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignRunMetadata | PartnerErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            org_slug=org_slug,
        )
    ).parsed
