from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.partner_error_response import PartnerErrorResponse
from ...models.segment_patch import SegmentPatch
from ...models.update_segment_response_200 import UpdateSegmentResponse200
from ...models.update_segment_response_429 import UpdateSegmentResponse429
from ...models.update_segment_response_503_type_0 import UpdateSegmentResponse503Type0
from ...models.update_segment_response_503_type_1 import UpdateSegmentResponse503Type1
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: SegmentPatch,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/segments/{id}/update".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
    | None
):
    if response.status_code == 200:
        response_200 = UpdateSegmentResponse200.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = UpdateSegmentResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PartnerErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:

        def _parse_response_503(
            data: object,
        ) -> UpdateSegmentResponse503Type0 | UpdateSegmentResponse503Type1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_503_type_0 = UpdateSegmentResponse503Type0.from_dict(data)

                return response_503_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_503_type_1 = UpdateSegmentResponse503Type1.from_dict(data)

            return response_503_type_1

        response_503 = _parse_response_503(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
]:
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
    body: SegmentPatch,
) -> Response[
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
]:
    """Update a segment

     Requires `segments:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 128 KiB (131,072 bytes). Omitted fields remain unchanged.
    The path ID selects the record. Every save queues recalculation and supersedes any calculation in
    progress. Both segment writes share 6 attempts per rolling 60 seconds per selected organization
    across credentials, checked before formula validation. Reads do not count.

    Args:
        id (str):
        body (SegmentPatch): Supply at least one writable field besides org_slug.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerErrorResponse | UpdateSegmentResponse200 | UpdateSegmentResponse429 | UpdateSegmentResponse503Type0 | UpdateSegmentResponse503Type1]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentPatch,
) -> (
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
    | None
):
    """Update a segment

     Requires `segments:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 128 KiB (131,072 bytes). Omitted fields remain unchanged.
    The path ID selects the record. Every save queues recalculation and supersedes any calculation in
    progress. Both segment writes share 6 attempts per rolling 60 seconds per selected organization
    across credentials, checked before formula validation. Reads do not count.

    Args:
        id (str):
        body (SegmentPatch): Supply at least one writable field besides org_slug.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerErrorResponse | UpdateSegmentResponse200 | UpdateSegmentResponse429 | UpdateSegmentResponse503Type0 | UpdateSegmentResponse503Type1
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentPatch,
) -> Response[
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
]:
    """Update a segment

     Requires `segments:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 128 KiB (131,072 bytes). Omitted fields remain unchanged.
    The path ID selects the record. Every save queues recalculation and supersedes any calculation in
    progress. Both segment writes share 6 attempts per rolling 60 seconds per selected organization
    across credentials, checked before formula validation. Reads do not count.

    Args:
        id (str):
        body (SegmentPatch): Supply at least one writable field besides org_slug.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerErrorResponse | UpdateSegmentResponse200 | UpdateSegmentResponse429 | UpdateSegmentResponse503Type0 | UpdateSegmentResponse503Type1]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SegmentPatch,
) -> (
    PartnerErrorResponse
    | UpdateSegmentResponse200
    | UpdateSegmentResponse429
    | UpdateSegmentResponse503Type0
    | UpdateSegmentResponse503Type1
    | None
):
    """Update a segment

     Requires `segments:write`. Send one JSON object with no repeated keys. Never put `org_slug` in the
    query. Maximum body including whitespace: 128 KiB (131,072 bytes). Omitted fields remain unchanged.
    The path ID selects the record. Every save queues recalculation and supersedes any calculation in
    progress. Both segment writes share 6 attempts per rolling 60 seconds per selected organization
    across credentials, checked before formula validation. Reads do not count.

    Args:
        id (str):
        body (SegmentPatch): Supply at least one writable field besides org_slug.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerErrorResponse | UpdateSegmentResponse200 | UpdateSegmentResponse429 | UpdateSegmentResponse503Type0 | UpdateSegmentResponse503Type1
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
