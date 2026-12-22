from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.campaign_run_metadata_channel import CampaignRunMetadataChannel
from ..models.campaign_run_metadata_status import CampaignRunMetadataStatus
from ..models.campaign_run_metadata_type import CampaignRunMetadataType

T = TypeVar("T", bound="CampaignRunMetadata")


@_attrs_define
class CampaignRunMetadata:
    """
    Attributes:
        id (str): Campaign run id.
        type_ (CampaignRunMetadataType):
        channel (CampaignRunMetadataChannel):
        status (CampaignRunMetadataStatus):
        campaign_id (None | str): Campaign id, or null when the run has no campaign.
        send_at (datetime.datetime | None): Scheduled send time, or null for an instant run.
        created_at (datetime.datetime): UTC creation time.
        contact_count (int): Stored recipient count for the run.
    """

    id: str
    type_: CampaignRunMetadataType
    channel: CampaignRunMetadataChannel
    status: CampaignRunMetadataStatus
    campaign_id: None | str
    send_at: datetime.datetime | None
    created_at: datetime.datetime
    contact_count: int

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        channel = self.channel.value

        status = self.status.value

        campaign_id: None | str
        campaign_id = self.campaign_id

        send_at: None | str
        if isinstance(self.send_at, datetime.datetime):
            send_at = self.send_at.isoformat()
        else:
            send_at = self.send_at

        created_at = self.created_at.isoformat()

        contact_count = self.contact_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "channel": channel,
                "status": status,
                "campaign_id": campaign_id,
                "send_at": send_at,
                "created_at": created_at,
                "contact_count": contact_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = CampaignRunMetadataType(d.pop("type"))

        channel = CampaignRunMetadataChannel(d.pop("channel"))

        status = CampaignRunMetadataStatus(d.pop("status"))

        def _parse_campaign_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        campaign_id = _parse_campaign_id(d.pop("campaign_id"))

        def _parse_send_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_at_type_0 = datetime.datetime.fromisoformat(data)

                return send_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        send_at = _parse_send_at(d.pop("send_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        contact_count = d.pop("contact_count")

        campaign_run_metadata = cls(
            id=id,
            type_=type_,
            channel=channel,
            status=status,
            campaign_id=campaign_id,
            send_at=send_at,
            created_at=created_at,
            contact_count=contact_count,
        )

        return campaign_run_metadata
