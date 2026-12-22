from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.campaign_launch_immediate_request_type import (
    CampaignLaunchImmediateRequestType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CampaignLaunchImmediateRequest")


@_attrs_define
class CampaignLaunchImmediateRequest:
    """
    Attributes:
        campaign_id (str): Campaign id in the selected organization.
        type_ (CampaignLaunchImmediateRequestType):
        segment_id (str | Unset): Optional segment override. Must belong to the selected organization.
        send_at (str | Unset): Must be omitted for `run` and `test_run`.
        org_slug (str | Unset): Organization slug. Omit to use the credential's default organization.
    """

    campaign_id: str
    type_: CampaignLaunchImmediateRequestType
    segment_id: str | Unset = UNSET
    send_at: str | Unset = UNSET
    org_slug: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign_id = self.campaign_id

        type_ = self.type_.value

        segment_id = self.segment_id

        send_at = self.send_at

        org_slug = self.org_slug

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaign_id": campaign_id,
                "type": type_,
            }
        )
        if segment_id is not UNSET:
            field_dict["segment_id"] = segment_id
        if send_at is not UNSET:
            field_dict["send_at"] = send_at
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        campaign_id = d.pop("campaign_id")

        type_ = CampaignLaunchImmediateRequestType(d.pop("type"))

        segment_id = d.pop("segment_id", UNSET)

        send_at = d.pop("send_at", UNSET)

        org_slug = d.pop("org_slug", UNSET)

        campaign_launch_immediate_request = cls(
            campaign_id=campaign_id,
            type_=type_,
            segment_id=segment_id,
            send_at=send_at,
            org_slug=org_slug,
        )

        campaign_launch_immediate_request.additional_properties = d
        return campaign_launch_immediate_request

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
