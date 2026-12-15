from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.verification_inbound_request_type_0_channel import (
    VerificationInboundRequestType0Channel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_email_initial_case import VerificationEmailInitialCase


T = TypeVar("T", bound="VerificationInboundRequestType0")


@_attrs_define
class VerificationInboundRequestType0:
    """
    Attributes:
        channel (VerificationInboundRequestType0Channel):
        campaign_id (str): Required. A campaign in the selected organization on the same channel. Example:
            campaign_example.
        instructions (list[str]): Instruction columns. Required on inbound.
        cases (list[VerificationEmailInitialCase]):
        org_slug (str | Unset): Organization slug. Omit to use the credential's default organization. A blank value is
            `400 invalid_request`. A slug that is not an active organization on the credential is `403` with `error` exactly
            `organization not authorized` and no other fields. Example: acme-west.
    """

    channel: VerificationInboundRequestType0Channel
    campaign_id: str
    instructions: list[str]
    cases: list[VerificationEmailInitialCase]
    org_slug: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        campaign_id = self.campaign_id

        instructions = self.instructions

        cases = []
        for cases_item_data in self.cases:
            cases_item = cases_item_data.to_dict()
            cases.append(cases_item)

        org_slug = self.org_slug

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channel": channel,
                "campaign_id": campaign_id,
                "instructions": instructions,
                "cases": cases,
            }
        )
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_email_initial_case import (
            VerificationEmailInitialCase,
        )  # noqa: PLC0415

        d = dict(src_dict)
        channel = VerificationInboundRequestType0Channel(d.pop("channel"))

        campaign_id = d.pop("campaign_id")

        instructions = cast(list[str], d.pop("instructions"))

        cases = []
        _cases = d.pop("cases")
        for cases_item_data in _cases:
            cases_item = VerificationEmailInitialCase.from_dict(cases_item_data)

            cases.append(cases_item)

        org_slug = d.pop("org_slug", UNSET)

        verification_inbound_request_type_0 = cls(
            channel=channel,
            campaign_id=campaign_id,
            instructions=instructions,
            cases=cases,
            org_slug=org_slug,
        )

        return verification_inbound_request_type_0
