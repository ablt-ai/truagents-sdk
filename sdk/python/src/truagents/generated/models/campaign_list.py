from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campaign_list_campaigns_item import CampaignListCampaignsItem


T = TypeVar("T", bound="CampaignList")


@_attrs_define
class CampaignList:
    """
    Attributes:
        campaigns (list[CampaignListCampaignsItem]):
        next_cursor (str | Unset):
    """

    campaigns: list[CampaignListCampaignsItem]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        campaigns = []
        for campaigns_item_data in self.campaigns:
            campaigns_item = campaigns_item_data.to_dict()
            campaigns.append(campaigns_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "campaigns": campaigns,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_list_campaigns_item import CampaignListCampaignsItem  # noqa: PLC0415

        d = dict(src_dict)
        campaigns = []
        _campaigns = d.pop("campaigns")
        for campaigns_item_data in _campaigns:
            campaigns_item = CampaignListCampaignsItem.from_dict(campaigns_item_data)

            campaigns.append(campaigns_item)

        next_cursor = d.pop("next_cursor", UNSET)

        campaign_list = cls(
            campaigns=campaigns,
            next_cursor=next_cursor,
        )

        return campaign_list
