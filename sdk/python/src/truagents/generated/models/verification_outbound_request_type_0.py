from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verification_outbound_request_type_0_channel import (
    VerificationOutboundRequestType0Channel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_email_outbound_case import VerificationEmailOutboundCase


T = TypeVar("T", bound="VerificationOutboundRequestType0")


@_attrs_define
class VerificationOutboundRequestType0:
    """
    Attributes:
        channel (VerificationOutboundRequestType0Channel):
        cases (list[VerificationEmailOutboundCase]):
        org_slug (str | Unset): Organization slug. Omit to use the credential's default organization. A blank value is
            `400 invalid_request`. A slug that is not an active organization on the credential is `403` with `error` exactly
            `organization not authorized` and no other fields. Example: acme-west.
        instructions (list[str] | Unset): Instruction columns. Required unless `campaign_id` is set. Omitting
            `instructions` then uses that campaign's instruction as the one column. When both are sent, `instructions` are
            the columns. An empty array is invalid.
        campaign_id (str | Unset): Campaign in the selected organization on the same channel. On outbound, send this or
            `instructions` or both. When `instructions` is omitted, this campaign supplies the one column. Example:
            campaign_example.
    """

    channel: VerificationOutboundRequestType0Channel
    cases: list[VerificationEmailOutboundCase]
    org_slug: str | Unset = UNSET
    instructions: list[str] | Unset = UNSET
    campaign_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        cases = []
        for cases_item_data in self.cases:
            cases_item = cases_item_data.to_dict()
            cases.append(cases_item)

        org_slug = self.org_slug

        instructions: list[str] | Unset = UNSET
        if not isinstance(self.instructions, Unset):
            instructions = self.instructions

        campaign_id = self.campaign_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "cases": cases,
            }
        )
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if campaign_id is not UNSET:
            field_dict["campaign_id"] = campaign_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_email_outbound_case import (
            VerificationEmailOutboundCase,
        )  # noqa: PLC0415

        d = dict(src_dict)
        channel = VerificationOutboundRequestType0Channel(d.pop("channel"))

        cases = []
        _cases = d.pop("cases")
        for cases_item_data in _cases:
            cases_item = VerificationEmailOutboundCase.from_dict(cases_item_data)

            cases.append(cases_item)

        org_slug = d.pop("org_slug", UNSET)

        instructions = cast(list[str], d.pop("instructions", UNSET))

        campaign_id = d.pop("campaign_id", UNSET)

        verification_outbound_request_type_0 = cls(
            channel=channel,
            cases=cases,
            org_slug=org_slug,
            instructions=instructions,
            campaign_id=campaign_id,
        )

        verification_outbound_request_type_0.additional_properties = d
        return verification_outbound_request_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
