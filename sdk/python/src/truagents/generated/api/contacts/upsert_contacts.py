from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contacts_batch_request import ContactsBatchRequest
from ...models.contacts_batch_response import ContactsBatchResponse
from ...models.partner_error_response import PartnerErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: ContactsBatchRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/contacts/add",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ContactsBatchResponse | PartnerErrorResponse | None:
    if response.status_code == 200:
        response_200 = ContactsBatchResponse.from_dict(response.json())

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
) -> Response[ContactsBatchResponse | PartnerErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ContactsBatchRequest,
) -> Response[ContactsBatchResponse | PartnerErrorResponse]:
    """Create or update contacts in a batch

     Creates new contacts and updates existing ones in the selected organization. The body is strict
    JSON: unknown fields on the envelope or on an item are `400 invalid request body`. At most 10,000
    items. `email` is not required; a phone-only item is valid. An item whose email and phone are both
    empty after normalization is skipped with reason `empty_email_and_phone`. On a match, email and
    phone are not overwritten. Requires `contacts:write`. Body cap 10 MiB. No unsubscribe-style 429
    quota. See [Contacts API](/integrations/contacts-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        body (ContactsBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactsBatchResponse | PartnerErrorResponse]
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
    body: ContactsBatchRequest,
) -> ContactsBatchResponse | PartnerErrorResponse | None:
    """Create or update contacts in a batch

     Creates new contacts and updates existing ones in the selected organization. The body is strict
    JSON: unknown fields on the envelope or on an item are `400 invalid request body`. At most 10,000
    items. `email` is not required; a phone-only item is valid. An item whose email and phone are both
    empty after normalization is skipped with reason `empty_email_and_phone`. On a match, email and
    phone are not overwritten. Requires `contacts:write`. Body cap 10 MiB. No unsubscribe-style 429
    quota. See [Contacts API](/integrations/contacts-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        body (ContactsBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactsBatchResponse | PartnerErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ContactsBatchRequest,
) -> Response[ContactsBatchResponse | PartnerErrorResponse]:
    """Create or update contacts in a batch

     Creates new contacts and updates existing ones in the selected organization. The body is strict
    JSON: unknown fields on the envelope or on an item are `400 invalid request body`. At most 10,000
    items. `email` is not required; a phone-only item is valid. An item whose email and phone are both
    empty after normalization is skipped with reason `empty_email_and_phone`. On a match, email and
    phone are not overwritten. Requires `contacts:write`. Body cap 10 MiB. No unsubscribe-style 429
    quota. See [Contacts API](/integrations/contacts-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        body (ContactsBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactsBatchResponse | PartnerErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ContactsBatchRequest,
) -> ContactsBatchResponse | PartnerErrorResponse | None:
    """Create or update contacts in a batch

     Creates new contacts and updates existing ones in the selected organization. The body is strict
    JSON: unknown fields on the envelope or on an item are `400 invalid request body`. At most 10,000
    items. `email` is not required; a phone-only item is valid. An item whose email and phone are both
    empty after normalization is skipped with reason `empty_email_and_phone`. On a match, email and
    phone are not overwritten. Requires `contacts:write`. Body cap 10 MiB. No unsubscribe-style 429
    quota. See [Contacts API](/integrations/contacts-api). Where this spec and that page disagree, the
    page is authoritative.

    Args:
        body (ContactsBatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactsBatchResponse | PartnerErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
