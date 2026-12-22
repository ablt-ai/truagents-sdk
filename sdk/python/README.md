# truagents — Python SDK for the TruAgents public API

[![PyPI version](https://img.shields.io/pypi/v/truagents.svg)](https://pypi.org/project/truagents/)
[![Python versions](https://img.shields.io/pypi/pyversions/truagents.svg)](https://pypi.org/project/truagents/)
[![CI](https://github.com/ablt-ai/truagents-sdk/actions/workflows/contract-python.yml/badge.svg)](https://github.com/ablt-ai/truagents-sdk/actions/workflows/contract-python.yml)

Official Python SDK for the [TruAgents public API](https://docs.truagents.com).
Handles Client tokens and OAuth, retries, rate limiting, and observability so
you can focus on the business logic.

## Install

```bash
pip install truagents
```

Requires Python `>= 3.11`.

## Quickstart (sync)

```python
from truagents import Client

with Client(client_id="...", client_secret="...") as client:
    resp = client.list_email_unsubscribes()
    for record in resp.data:
        print(record.email, record.unsubscribed)
```

## Quickstart (async)

```python
import asyncio

from truagents import AsyncClient


async def main() -> None:
    async with AsyncClient(client_id="...", client_secret="...") as client:
        resp = await client.list_email_unsubscribes()
        for record in resp.data:
            print(record.email, record.unsubscribed)


asyncio.run(main())
```

## Writing unsubscribes

Opt identifiers out with `add_*` and back in with `remove_*` — the verb is the
direction, so items carry only the identifier. Batches are all-or-nothing: any
invalid item aborts the whole batch (zero rows written) and raises
`errors.InvalidItemError`.

```python
from truagents import Client
from truagents.generated.models.email_unsubscribe_batch_request import (
    EmailUnsubscribeBatchRequest,
)
from truagents.generated.models.email_unsubscribe_item import EmailUnsubscribeItem

with Client(client_id="...", client_secret="...") as client:
    groups = client.list_unsubscribe_groups()
    group_id = groups.data[0].id

    batch = EmailUnsubscribeBatchRequest(
        items=[EmailUnsubscribeItem(email="john@example.com")],
        group_id=group_id,
    )
    result = client.add_email_unsubscribes(batch)
    print(result.group_id, result.processed)

    client.remove_email_unsubscribes(batch)
```

Target a batch with **either** `group_id` **or** `org_slug`, never both — the
two are mutually exclusive and the server rejects a request that carries both.
Omit both to write to the key's default organization. SMS and voice mirror this
shape via `add_sms_unsubscribes` / `remove_sms_unsubscribes` and
`add_voice_unsubscribes` / `remove_voice_unsubscribes` (items carry `phone=`).

## Authentication

Pass one credential. A Client token is sent on every call in the `Token` header.
There is no exchange or refresh:

```python
from truagents import Client

with Client(client_token="tru_ct_<client_token>") as client:
    resp = client.list_email_unsubscribes()
```

An OAuth API key is exchanged for a bearer access token. `TokenManager` (owned
by the client) mints an access token via
`client_credentials` on the first request and refreshes it via `refresh_token`
`refresh_threshold_seconds` before the server-side expiry (default: 60s).
Concurrent callers are de-duplicated: a thundering herd of sync threads or
async coroutines results in a single `/oauth/token` round-trip.

If the cached refresh token is rejected with `invalid_grant` (RFC 6749 §5.2
family revoke), the manager transparently drops it and re-mints via
`client_credentials`. Partners never see the intermediate `InvalidGrant`.

**A mid-flight `TokenExpired` (HTTP 401) on an API endpoint is NOT
auto-remedied.** It signals that your credentials were revoked externally and
you need to investigate. This is a deliberate design decision — silently
re-minting on 401 would mask real revocations.

## Contacts and campaign runs

Both `Client` and `AsyncClient` support these five methods. Pass `org_slug`
on the request body for writes and as a keyword argument for reads. Omit it
for the credential's default organization.

```python
from truagents import Client
from truagents.generated.models import ContactItem, ContactsBatchRequest
from truagents.generated.types import UNSET

with Client(client_id="...", client_secret="...") as client:
    result = client.upsert_contacts(ContactsBatchRequest(
        org_slug="west", items=[ContactItem(phone="+15551234567")]
    ))
    print(result.processed_count, result.skipped_count)
    for skipped in result.skipped:
        print(skipped.reason)

    page = client.list_campaign_runs(org_slug="west", limit=20)
    if page.runs:
        run = client.get_campaign_run(page.runs[0].id, org_slug="west")
    if page.next_cursor is not UNSET:
        next_page = client.list_campaign_runs(org_slug="west", limit=20, cursor=page.next_cursor)
```

A successful batch can still contain skipped contacts. Inspect each entry's
`contact`, `reason` and `conflicting_contacts`. Run IDs are opaque strings;
`campaign_id` and `send_at` can be `None`. Each list call returns one page.

**Triggers and launches create real runs.** To trigger a campaign for one
contact, pass a dictionary with `campaign_id` and an email or phone number.
`CampaignRunAddRequest` is a `TypedDict`.

```python
from truagents import CampaignRunAddRequest, Client

with Client(client_id="...", client_secret="...") as client:
    trigger = client.create_campaign_trigger(CampaignRunAddRequest(
        campaign_id="welcome", email="avery@example.com", org_slug="west"
    ))
```

To launch a campaign, choose one of the following bodies. Omit `send_at`
for `RUN` and `TEST_RUN`. For `SCHEDULE`, supply a future time ending in
`Z`. The API reads it as the organization's local clock time, not UTC;
do not convert it before sending.

```python
from truagents import Client
from truagents.generated.models import (
    CampaignLaunchImmediateRequest, CampaignLaunchImmediateRequestType,
    CampaignLaunchScheduleRequest, CampaignLaunchScheduleRequestType,
)

immediate = CampaignLaunchImmediateRequest(
    campaign_id="welcome", type_=CampaignLaunchImmediateRequestType.TEST_RUN,
)
scheduled = CampaignLaunchScheduleRequest(
    campaign_id="welcome", type_=CampaignLaunchScheduleRequestType.SCHEDULE,
    send_at="2099-06-01T09:00:00Z",
)
with Client(client_id="...", client_secret="...") as client:
    launch = client.launch_campaign_run(scheduled)
```

## Verification

Create a run, then read it. `202` returns only the run id and `status`
`pending`. Generation finishes after that response. These calls do not send
email or SMS.

```python
from truagents import Client
from truagents.generated.models.verification_email_outbound_case import (
    VerificationEmailOutboundCase,
)
from truagents.generated.models.verification_outbound_request_type_0 import (
    VerificationOutboundRequestType0,
)
from truagents.generated.models.verification_outbound_request_type_0_channel import (
    VerificationOutboundRequestType0Channel,
)

with Client(client_id="...", client_secret="...") as client:
    created = client.create_verification_outbound(
        VerificationOutboundRequestType0(
            channel=VerificationOutboundRequestType0Channel.EMAIL,
            instructions=["Write a short introduction."],
            cases=[
                VerificationEmailOutboundCase(
                    name="Avery Chen",
                    email="avery.chen@example.com",
                )
            ],
        )
    )
    run = client.get_verification_run(str(created.id))
```

`create_verification_inbound` takes an inbound request. `list_verification_runs`
returns run metadata. The same four methods exist on `AsyncClient`.

## Retries + rate limiting

`upsert_contacts`, `create_campaign_trigger`, `launch_campaign_run` and both
verification creates **never retry automatically**. If the outcome is unclear,
check the contacts or runs before resubmitting. A repeated upsert can change
counts and skipped entries; a repeated trigger, launch or verification create
can start another run.

For other requests, including campaign reads, the shared `RetryPolicy` applies:

| Failure                          | Retry?                                    |
|----------------------------------|-------------------------------------------|
| `NetworkError`                   | Yes                                       |
| `ServerError` (5xx)              | Yes                                       |
| `RateLimited` (HTTP 429)         | Yes — honours `Retry-After` (capped at 60s). |
| `InvalidRequest` (HTTP 400)      | No                                        |
| `NotFound` (HTTP 404)            | No                                        |
| `TokenExpired` (HTTP 401)        | No                                        |

Override defaults by constructing your own `RetryPolicy`:

```python
from truagents import Client, RetryPolicy

policy = RetryPolicy(max_attempts=5, base_delay=0.1, retry_after_cap=30.0)
client = Client(client_id="...", client_secret="...", retry=policy)
```

## Observability hooks

`Hooks` fire around every HTTP call (token endpoint and API endpoint alike).
Broken hooks never break an SDK call — they are logged and swallowed.

**Do not log raw response bodies.** Hooks receive API resource responses
without redaction. Skipped contacts can include email addresses, phone
numbers, custom attributes and conflict details.

```python
from truagents import Client, Hooks, Request, Response


def log_request(req: Request) -> None:
    print(f"-> {req.method} {req.url}")


def log_response(resp: Response, elapsed_ms: float) -> None:
    print(f"<- {resp.status_code} ({elapsed_ms:.0f}ms)")


hooks = Hooks(on_request=log_request, on_response=log_response)
client = Client(client_id="...", client_secret="...", hooks=hooks)
```

## Error handling

All SDK exceptions inherit from `truagents.errors.TruAgentsError`.

| Exception            | Raised when                                        |
|----------------------|----------------------------------------------------|
| `AuthError`          | Base of OAuth token endpoint failures.             |
| `InvalidClient`      | Token endpoint returned 401 (bad client_id/secret). |
| `InvalidGrant`       | Token endpoint returned 400 `invalid_grant`. Almost always caught + recovered internally. |
| `TokenExpired`       | API endpoint returned 401 (external revocation).    |
| `APIError`           | Base of API endpoint failures.                     |
| `InvalidRequest`     | API endpoint returned 400.                         |
| `InvalidItemError`   | API endpoint returned 400 `invalid_item` — a batch item failed validation; carries `item_index` + `item_error`, zero rows persisted. Subclass of `InvalidRequest`. |
| `NotFound`           | API endpoint returned 404.                         |
| `RateLimited`        | API endpoint returned 429. Carries `retry_after`.  |
| `ServerError`        | API endpoint returned 5xx.                         |
| `NetworkError`       | Transport failure (DNS, connection reset, timeout). Wraps the underlying `httpx2` exception. |

Every subclass carries a `code` class variable (e.g. `"INVALID_CLIENT"`) so
you can log it without importing the class.

## Version stability

The SDK is at `0.x`. Minor bumps may introduce breaking changes. See
[`docs/versioning.md`](../../docs/versioning.md) at the repository root for
the full policy and the `1.0.0` promotion criteria.

## Links

- Homepage: <https://github.com/ablt-ai/truagents-sdk>
- Docs: <https://docs.truagents.com>
- Issues: <https://github.com/ablt-ai/truagents-sdk/issues>
- License: Apache 2.0 (see [`LICENSE`](../../LICENSE))
