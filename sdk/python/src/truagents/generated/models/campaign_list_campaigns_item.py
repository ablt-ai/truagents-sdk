from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.campaign_list_campaigns_item_channel import (
    CampaignListCampaignsItemChannel,
)

T = TypeVar("T", bound="CampaignListCampaignsItem")


@_attrs_define
class CampaignListCampaignsItem:
    """
    Attributes:
        id (str):
        name (str):
        channel (CampaignListCampaignsItemChannel):
        is_active (bool):
        created_at (datetime.datetime):
    """

    id: str
    name: str
    channel: CampaignListCampaignsItemChannel
    is_active: bool
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        channel = self.channel.value

        is_active = self.is_active

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "channel": channel,
                "is_active": is_active,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        channel = CampaignListCampaignsItemChannel(d.pop("channel"))

        is_active = d.pop("is_active")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        campaign_list_campaigns_item = cls(
            id=id,
            name=name,
            channel=channel,
            is_active=is_active,
            created_at=created_at,
        )

        return campaign_list_campaigns_item
