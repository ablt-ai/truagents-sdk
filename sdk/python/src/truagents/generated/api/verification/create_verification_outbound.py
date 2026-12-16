from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_verification_outbound_response_400 import (
    CreateVerificationOutboundResponse400,
)
from ...models.create_verification_outbound_response_401 import (
    CreateVerificationOutboundResponse401,
)
from ...models.create_verification_outbound_response_403 import (
    CreateVerificationOutboundResponse403,
)
from ...models.create_verification_outbound_response_500 import (
    CreateVerificationOutboundResponse500,
)
from ...models.verification_accepted import VerificationAccepted
from ...models.verification_outbound_request_type_0 import (
    VerificationOutboundRequestType0,
)
from ...models.verification_outbound_request_type_1 import (
    VerificationOutboundRequestType1,
)
from ...models.verification_outbound_request_type_2 import (
    VerificationOutboundRequestType2,
)
from ...models.verification_outbound_request_type_3 import (
    VerificationOutboundRequestType3,
)
from ...types import Response


def _get_kwargs(
    *,
    body: VerificationOutboundRequestType0
    | VerificationOutboundRequestType1
    | VerificationOutboundRequestType2
    | VerificationOutboundRequestType3,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/verification/outbound",
    }

    if isinstance(body, VerificationOutboundRequestType0):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VerificationOutboundRequestType1):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, VerificationOutboundRequestType2):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
    | VerificationAccepted
    | None
):
    if response.status_code == 202:
        response_202 = VerificationAccepted.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = CreateVerificationOutboundResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreateVerificationOutboundResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CreateVerificationOutboundResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = CreateVerificationOutboundResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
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
    body: VerificationOutboundRequestType0
    | VerificationOutboundRequestType1
    | VerificationOutboundRequestType2
    | VerificationOutboundRequestType3,
) -> Response[
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
    | VerificationAccepted
]:
    """Create an outbound verification run

     Generates email or SMS for the rows and instructions you send. There is no inbound message. `202`
    returns only `id` and `status` `pending`. One JSON object, at most 1 MiB, with no query string.
    Property names are snake_case (`a`–`z` and `_` only). Unknown fields, duplicate keys, null, numbers,
    and booleans are rejected. Do not send `direction`; the path sets it. Send exactly one row source. A
    run accepts at most 10,000 pairs (rows × instructions). A request that already exceeds that cap is
    `400 invalid_request` and creates no run. A segment that would exceed the cap fails the whole run
    later with `preparation_failed` and no results. If the budget cannot cover every pair, the run fails
    with `budget_denied` and no results. The run does not send email or SMS. A new call creates a new
    run; a finished run is not regenerated, and the same inputs are not a promise of the same text. Runs
    and results are kept for three years. Requires `verification:run`, which does not grant
    `verification:read`. Every response includes `Cache-Control: no-store`. See [Verification
    API](/integrations/verification-api). Where this spec and that page disagree, the page is
    authoritative.

    Args:
        body (VerificationOutboundRequestType0 | VerificationOutboundRequestType1 |
            VerificationOutboundRequestType2 | VerificationOutboundRequestType3): Outbound create
            body. Send exactly one row source: `cases`, `contact_ids`, or `segment_id`. Send
            `instructions` or `campaign_id` or both. Do not send `received`, `parent_result_id`, or
            `direction`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateVerificationOutboundResponse400 | CreateVerificationOutboundResponse401 | CreateVerificationOutboundResponse403 | CreateVerificationOutboundResponse500 | VerificationAccepted]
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
    body: VerificationOutboundRequestType0
    | VerificationOutboundRequestType1
    | VerificationOutboundRequestType2
    | VerificationOutboundRequestType3,
) -> (
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
    | VerificationAccepted
    | None
):
    """Create an outbound verification run

     Generates email or SMS for the rows and instructions you send. There is no inbound message. `202`
    returns only `id` and `status` `pending`. One JSON object, at most 1 MiB, with no query string.
    Property names are snake_case (`a`–`z` and `_` only). Unknown fields, duplicate keys, null, numbers,
    and booleans are rejected. Do not send `direction`; the path sets it. Send exactly one row source. A
    run accepts at most 10,000 pairs (rows × instructions). A request that already exceeds that cap is
    `400 invalid_request` and creates no run. A segment that would exceed the cap fails the whole run
    later with `preparation_failed` and no results. If the budget cannot cover every pair, the run fails
    with `budget_denied` and no results. The run does not send email or SMS. A new call creates a new
    run; a finished run is not regenerated, and the same inputs are not a promise of the same text. Runs
    and results are kept for three years. Requires `verification:run`, which does not grant
    `verification:read`. Every response includes `Cache-Control: no-store`. See [Verification
    API](/integrations/verification-api). Where this spec and that page disagree, the page is
    authoritative.

    Args:
        body (VerificationOutboundRequestType0 | VerificationOutboundRequestType1 |
            VerificationOutboundRequestType2 | VerificationOutboundRequestType3): Outbound create
            body. Send exactly one row source: `cases`, `contact_ids`, or `segment_id`. Send
            `instructions` or `campaign_id` or both. Do not send `received`, `parent_result_id`, or
            `direction`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateVerificationOutboundResponse400 | CreateVerificationOutboundResponse401 | CreateVerificationOutboundResponse403 | CreateVerificationOutboundResponse500 | VerificationAccepted
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VerificationOutboundRequestType0
    | VerificationOutboundRequestType1
    | VerificationOutboundRequestType2
    | VerificationOutboundRequestType3,
) -> Response[
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
    | VerificationAccepted
]:
    """Create an outbound verification run

     Generates email or SMS for the rows and instructions you send. There is no inbound message. `202`
    returns only `id` and `status` `pending`. One JSON object, at most 1 MiB, with no query string.
    Property names are snake_case (`a`–`z` and `_` only). Unknown fields, duplicate keys, null, numbers,
    and booleans are rejected. Do not send `direction`; the path sets it. Send exactly one row source. A
    run accepts at most 10,000 pairs (rows × instructions). A request that already exceeds that cap is
    `400 invalid_request` and creates no run. A segment that would exceed the cap fails the whole run
    later with `preparation_failed` and no results. If the budget cannot cover every pair, the run fails
    with `budget_denied` and no results. The run does not send email or SMS. A new call creates a new
    run; a finished run is not regenerated, and the same inputs are not a promise of the same text. Runs
    and results are kept for three years. Requires `verification:run`, which does not grant
    `verification:read`. Every response includes `Cache-Control: no-store`. See [Verification
    API](/integrations/verification-api). Where this spec and that page disagree, the page is
    authoritative.

    Args:
        body (VerificationOutboundRequestType0 | VerificationOutboundRequestType1 |
            VerificationOutboundRequestType2 | VerificationOutboundRequestType3): Outbound create
            body. Send exactly one row source: `cases`, `contact_ids`, or `segment_id`. Send
            `instructions` or `campaign_id` or both. Do not send `received`, `parent_result_id`, or
            `direction`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateVerificationOutboundResponse400 | CreateVerificationOutboundResponse401 | CreateVerificationOutboundResponse403 | CreateVerificationOutboundResponse500 | VerificationAccepted]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: VerificationOutboundRequestType0
    | VerificationOutboundRequestType1
    | VerificationOutboundRequestType2
    | VerificationOutboundRequestType3,
) -> (
    CreateVerificationOutboundResponse400
    | CreateVerificationOutboundResponse401
    | CreateVerificationOutboundResponse403
    | CreateVerificationOutboundResponse500
    | VerificationAccepted
    | None
):
    """Create an outbound verification run

     Generates email or SMS for the rows and instructions you send. There is no inbound message. `202`
    returns only `id` and `status` `pending`. One JSON object, at most 1 MiB, with no query string.
    Property names are snake_case (`a`–`z` and `_` only). Unknown fields, duplicate keys, null, numbers,
    and booleans are rejected. Do not send `direction`; the path sets it. Send exactly one row source. A
    run accepts at most 10,000 pairs (rows × instructions). A request that already exceeds that cap is
    `400 invalid_request` and creates no run. A segment that would exceed the cap fails the whole run
    later with `preparation_failed` and no results. If the budget cannot cover every pair, the run fails
    with `budget_denied` and no results. The run does not send email or SMS. A new call creates a new
    run; a finished run is not regenerated, and the same inputs are not a promise of the same text. Runs
    and results are kept for three years. Requires `verification:run`, which does not grant
    `verification:read`. Every response includes `Cache-Control: no-store`. See [Verification
    API](/integrations/verification-api). Where this spec and that page disagree, the page is
    authoritative.

    Args:
        body (VerificationOutboundRequestType0 | VerificationOutboundRequestType1 |
            VerificationOutboundRequestType2 | VerificationOutboundRequestType3): Outbound create
            body. Send exactly one row source: `cases`, `contact_ids`, or `segment_id`. Send
            `instructions` or `campaign_id` or both. Do not send `received`, `parent_result_id`, or
            `direction`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateVerificationOutboundResponse400 | CreateVerificationOutboundResponse401 | CreateVerificationOutboundResponse403 | CreateVerificationOutboundResponse500 | VerificationAccepted
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
