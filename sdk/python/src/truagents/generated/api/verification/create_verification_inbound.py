from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_verification_inbound_response_400 import (
    CreateVerificationInboundResponse400,
)
from ...models.create_verification_inbound_response_401 import (
    CreateVerificationInboundResponse401,
)
from ...models.create_verification_inbound_response_403 import (
    CreateVerificationInboundResponse403,
)
from ...models.create_verification_inbound_response_500 import (
    CreateVerificationInboundResponse500,
)
from ...models.verification_accepted import VerificationAccepted
from ...models.verification_inbound_request_type_0 import (
    VerificationInboundRequestType0,
)
from ...models.verification_inbound_request_type_1 import (
    VerificationInboundRequestType1,
)
from ...models.verification_inbound_request_type_2 import (
    VerificationInboundRequestType2,
)
from ...models.verification_inbound_request_type_3 import (
    VerificationInboundRequestType3,
)
from ...types import Response


def _get_kwargs(
    *,
    body: VerificationInboundRequestType0
    | VerificationInboundRequestType1
    | VerificationInboundRequestType2
    | VerificationInboundRequestType3,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/verification/inbound",
    }

    if isinstance(body, VerificationInboundRequestType0):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VerificationInboundRequestType1):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VerificationInboundRequestType2):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
    | None
):
    if response.status_code == 202:
        response_202 = VerificationAccepted.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = CreateVerificationInboundResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateVerificationInboundResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CreateVerificationInboundResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = CreateVerificationInboundResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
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
    body: VerificationInboundRequestType0
    | VerificationInboundRequestType1
    | VerificationInboundRequestType2
    | VerificationInboundRequestType3,
) -> Response[
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
]:
    """Create an inbound verification run

     Generates a reply to the `received` message on each case. Send `campaign_id`, `instructions`, and
    `cases`. Omit `parent_result_id` for an initial inbound message; set it to reply to a successful
    result from an earlier run in the same organization and on the same channel, and omit `history` on
    those cases, including an empty array. `202` returns only `id` and `status` `pending`. One JSON
    object, at most 1 MiB, with no query string. Property names are snake_case (`a`–`z` and `_` only).
    Unknown fields, duplicate keys, null, numbers, and booleans are rejected. Do not send `direction`,
    `contact_ids`, or `segment_id`. The row source is `cases`. A run accepts at most 10,000 pairs (rows
    × instructions). A request that already exceeds that cap is `400 invalid_request` and creates no
    run. If the budget cannot cover every pair, the run fails with `budget_denied` and no results. The
    run does not send email or SMS. A new call creates a new run; a finished run is not regenerated, and
    the same inputs are not a promise of the same text. Runs and results are kept for three years.
    Requires `verification:run`, which does not grant `verification:read`. Every response includes
    `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where this spec
    and that page disagree, the page is authoritative.

    Args:
        body (VerificationInboundRequestType0 | VerificationInboundRequestType1 |
            VerificationInboundRequestType2 | VerificationInboundRequestType3): Inbound create body.
            `campaign_id`, `instructions`, and `cases` are required. Do not send `contact_ids`,
            `segment_id`, or `direction`. Omit `parent_result_id` for an initial inbound message. When
            `parent_result_id` is set, omit `history` on every case, including an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateVerificationInboundResponse400 | CreateVerificationInboundResponse401 | CreateVerificationInboundResponse403 | CreateVerificationInboundResponse500 | VerificationAccepted]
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
    body: VerificationInboundRequestType0
    | VerificationInboundRequestType1
    | VerificationInboundRequestType2
    | VerificationInboundRequestType3,
) -> (
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
    | None
):
    """Create an inbound verification run

     Generates a reply to the `received` message on each case. Send `campaign_id`, `instructions`, and
    `cases`. Omit `parent_result_id` for an initial inbound message; set it to reply to a successful
    result from an earlier run in the same organization and on the same channel, and omit `history` on
    those cases, including an empty array. `202` returns only `id` and `status` `pending`. One JSON
    object, at most 1 MiB, with no query string. Property names are snake_case (`a`–`z` and `_` only).
    Unknown fields, duplicate keys, null, numbers, and booleans are rejected. Do not send `direction`,
    `contact_ids`, or `segment_id`. The row source is `cases`. A run accepts at most 10,000 pairs (rows
    × instructions). A request that already exceeds that cap is `400 invalid_request` and creates no
    run. If the budget cannot cover every pair, the run fails with `budget_denied` and no results. The
    run does not send email or SMS. A new call creates a new run; a finished run is not regenerated, and
    the same inputs are not a promise of the same text. Runs and results are kept for three years.
    Requires `verification:run`, which does not grant `verification:read`. Every response includes
    `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where this spec
    and that page disagree, the page is authoritative.

    Args:
        body (VerificationInboundRequestType0 | VerificationInboundRequestType1 |
            VerificationInboundRequestType2 | VerificationInboundRequestType3): Inbound create body.
            `campaign_id`, `instructions`, and `cases` are required. Do not send `contact_ids`,
            `segment_id`, or `direction`. Omit `parent_result_id` for an initial inbound message. When
            `parent_result_id` is set, omit `history` on every case, including an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateVerificationInboundResponse400 | CreateVerificationInboundResponse401 | CreateVerificationInboundResponse403 | CreateVerificationInboundResponse500 | VerificationAccepted
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VerificationInboundRequestType0
    | VerificationInboundRequestType1
    | VerificationInboundRequestType2
    | VerificationInboundRequestType3,
) -> Response[
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
]:
    """Create an inbound verification run

     Generates a reply to the `received` message on each case. Send `campaign_id`, `instructions`, and
    `cases`. Omit `parent_result_id` for an initial inbound message; set it to reply to a successful
    result from an earlier run in the same organization and on the same channel, and omit `history` on
    those cases, including an empty array. `202` returns only `id` and `status` `pending`. One JSON
    object, at most 1 MiB, with no query string. Property names are snake_case (`a`–`z` and `_` only).
    Unknown fields, duplicate keys, null, numbers, and booleans are rejected. Do not send `direction`,
    `contact_ids`, or `segment_id`. The row source is `cases`. A run accepts at most 10,000 pairs (rows
    × instructions). A request that already exceeds that cap is `400 invalid_request` and creates no
    run. If the budget cannot cover every pair, the run fails with `budget_denied` and no results. The
    run does not send email or SMS. A new call creates a new run; a finished run is not regenerated, and
    the same inputs are not a promise of the same text. Runs and results are kept for three years.
    Requires `verification:run`, which does not grant `verification:read`. Every response includes
    `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where this spec
    and that page disagree, the page is authoritative.

    Args:
        body (VerificationInboundRequestType0 | VerificationInboundRequestType1 |
            VerificationInboundRequestType2 | VerificationInboundRequestType3): Inbound create body.
            `campaign_id`, `instructions`, and `cases` are required. Do not send `contact_ids`,
            `segment_id`, or `direction`. Omit `parent_result_id` for an initial inbound message. When
            `parent_result_id` is set, omit `history` on every case, including an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateVerificationInboundResponse400 | CreateVerificationInboundResponse401 | CreateVerificationInboundResponse403 | CreateVerificationInboundResponse500 | VerificationAccepted]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: VerificationInboundRequestType0
    | VerificationInboundRequestType1
    | VerificationInboundRequestType2
    | VerificationInboundRequestType3,
) -> (
    CreateVerificationInboundResponse400
    | CreateVerificationInboundResponse401
    | CreateVerificationInboundResponse403
    | CreateVerificationInboundResponse500
    | VerificationAccepted
    | None
):
    """Create an inbound verification run

     Generates a reply to the `received` message on each case. Send `campaign_id`, `instructions`, and
    `cases`. Omit `parent_result_id` for an initial inbound message; set it to reply to a successful
    result from an earlier run in the same organization and on the same channel, and omit `history` on
    those cases, including an empty array. `202` returns only `id` and `status` `pending`. One JSON
    object, at most 1 MiB, with no query string. Property names are snake_case (`a`–`z` and `_` only).
    Unknown fields, duplicate keys, null, numbers, and booleans are rejected. Do not send `direction`,
    `contact_ids`, or `segment_id`. The row source is `cases`. A run accepts at most 10,000 pairs (rows
    × instructions). A request that already exceeds that cap is `400 invalid_request` and creates no
    run. If the budget cannot cover every pair, the run fails with `budget_denied` and no results. The
    run does not send email or SMS. A new call creates a new run; a finished run is not regenerated, and
    the same inputs are not a promise of the same text. Runs and results are kept for three years.
    Requires `verification:run`, which does not grant `verification:read`. Every response includes
    `Cache-Control: no-store`. See [Verification API](/integrations/verification-api). Where this spec
    and that page disagree, the page is authoritative.

    Args:
        body (VerificationInboundRequestType0 | VerificationInboundRequestType1 |
            VerificationInboundRequestType2 | VerificationInboundRequestType3): Inbound create body.
            `campaign_id`, `instructions`, and `cases` are required. Do not send `contact_ids`,
            `segment_id`, or `direction`. Omit `parent_result_id` for an initial inbound message. When
            `parent_result_id` is set, omit `history` on every case, including an empty array.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateVerificationInboundResponse400 | CreateVerificationInboundResponse401 | CreateVerificationInboundResponse403 | CreateVerificationInboundResponse500 | VerificationAccepted
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
