from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_segment_response_429_error import UpdateSegmentResponse429Error

T = TypeVar("T", bound="UpdateSegmentResponse429")


@_attrs_define
class UpdateSegmentResponse429:
    """
    Attributes:
        error (UpdateSegmentResponse429Error):
    """

    error: UpdateSegmentResponse429Error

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
        error = UpdateSegmentResponse429Error(d.pop("error"))

        update_segment_response_429 = cls(
            error=error,
        )

        return update_segment_response_429
