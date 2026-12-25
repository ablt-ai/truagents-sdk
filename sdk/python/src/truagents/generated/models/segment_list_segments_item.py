from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.segment_list_segments_item_status import SegmentListSegmentsItemStatus

T = TypeVar("T", bound="SegmentListSegmentsItem")


@_attrs_define
class SegmentListSegmentsItem:
    """
    Attributes:
        id (str):
        name (str):
        status (SegmentListSegmentsItemStatus):
        created_at (datetime.datetime):
    """

    id: str
    name: str
    status: SegmentListSegmentsItemStatus
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        status = self.status.value

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        status = SegmentListSegmentsItemStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        segment_list_segments_item = cls(
            id=id,
            name=name,
            status=status,
            created_at=created_at,
        )

        return segment_list_segments_item
