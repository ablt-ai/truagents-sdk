from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.add_segment_response_429_error import AddSegmentResponse429Error

T = TypeVar("T", bound="AddSegmentResponse429")


@_attrs_define
class AddSegmentResponse429:
    """
    Attributes:
        error (AddSegmentResponse429Error):
    """

    error: AddSegmentResponse429Error

    def to_dict(self) -> dict[str, Any]:
        error = self.error.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = AddSegmentResponse429Error(d.pop("error"))

        add_segment_response_429 = cls(
            error=error,
        )

        return add_segment_response_429
