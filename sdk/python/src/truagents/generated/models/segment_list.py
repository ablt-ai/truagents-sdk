from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_list_segments_item import SegmentListSegmentsItem


T = TypeVar("T", bound="SegmentList")


@_attrs_define
class SegmentList:
    """
    Attributes:
        segments (list[SegmentListSegmentsItem]):
        next_cursor (str | Unset):
    """

    segments: list[SegmentListSegmentsItem]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        segments = []
        for segments_item_data in self.segments:
            segments_item = segments_item_data.to_dict()
            segments.append(segments_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segments": segments,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.segment_list_segments_item import SegmentListSegmentsItem  # noqa: PLC0415

        d = dict(src_dict)
        segments = []
        _segments = d.pop("segments")
        for segments_item_data in _segments:
            segments_item = SegmentListSegmentsItem.from_dict(segments_item_data)

            segments.append(segments_item)

        next_cursor = d.pop("next_cursor", UNSET)

        segment_list = cls(
            segments=segments,
            next_cursor=next_cursor,
        )

        return segment_list
