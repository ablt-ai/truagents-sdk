from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CampaignTriggerResponse")


@_attrs_define
class CampaignTriggerResponse:
    """
    Attributes:
        id (str): Campaign run id.
        status (str): Run status after admission. A trigger run starts as `scheduled`.
    """

    id: str
    status: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = d.pop("status")

        campaign_trigger_response = cls(
            id=id,
            status=status,
        )

        return campaign_trigger_response
