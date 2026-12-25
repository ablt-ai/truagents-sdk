from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_campaign_body import AddCampaignBody
from ...models.add_campaign_response_200 import AddCampaignResponse200
from ...models.partner_error_response import PartnerErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AddCampaignBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/campaigns/add",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AddCampaignResponse200 | PartnerErrorResponse | None:
    if response.status_code == 200:
        response_200 = AddCampaignResponse200.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = PartnerErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = PartnerErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 500:
        response_500 = PartnerErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AddCampaignResponse200 | PartnerErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddCampaignBody,
) -> Response[AddCampaignResponse200 | PartnerErrorResponse]:
    """Add a campaign

     Requires `campaigns:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 1 MiB (1,048,576 bytes). Name is required. Defaults:
    email, active campaign and responder, communication history enabled, non-static, not the default
    responder, empty text and null relations. After merge, name, instructions, drafter_instructions,
    responder_instructions, static_content, static_subject and static_preheader together must fit
    200,000 UTF-8 bytes including retained values. Saving does not launch a run.

    Args:
        body (AddCampaignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCampaignResponse200 | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AddCampaignBody,
) -> AddCampaignResponse200 | PartnerErrorResponse | None:
    """Add a campaign

     Requires `campaigns:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 1 MiB (1,048,576 bytes). Name is required. Defaults:
    email, active campaign and responder, communication history enabled, non-static, not the default
    responder, empty text and null relations. After merge, name, instructions, drafter_instructions,
    responder_instructions, static_content, static_subject and static_preheader together must fit
    200,000 UTF-8 bytes including retained values. Saving does not launch a run.

    Args:
        body (AddCampaignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCampaignResponse200 | PartnerErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddCampaignBody,
) -> Response[AddCampaignResponse200 | PartnerErrorResponse]:
    """Add a campaign

     Requires `campaigns:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 1 MiB (1,048,576 bytes). Name is required. Defaults:
    email, active campaign and responder, communication history enabled, non-static, not the default
    responder, empty text and null relations. After merge, name, instructions, drafter_instructions,
    responder_instructions, static_content, static_subject and static_preheader together must fit
    200,000 UTF-8 bytes including retained values. Saving does not launch a run.

    Args:
        body (AddCampaignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCampaignResponse200 | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AddCampaignBody,
) -> AddCampaignResponse200 | PartnerErrorResponse | None:
    """Add a campaign

     Requires `campaigns:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 1 MiB (1,048,576 bytes). Name is required. Defaults:
    email, active campaign and responder, communication history enabled, non-static, not the default
    responder, empty text and null relations. After merge, name, instructions, drafter_instructions,
    responder_instructions, static_content, static_subject and static_preheader together must fit
    200,000 UTF-8 bytes including retained values. Saving does not launch a run.

    Args:
        body (AddCampaignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCampaignResponse200 | PartnerErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
