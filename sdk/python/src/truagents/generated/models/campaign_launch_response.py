from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CampaignLaunchResponse")


@_attrs_define
class CampaignLaunchResponse:
    """
    Attributes:
        id (str): Campaign run id.
        status (str): Run status after launch. A launched run starts as `rag`.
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

        campaign_launch_response = cls(
            id=id,
            status=status,
        )

        return campaign_launch_response
