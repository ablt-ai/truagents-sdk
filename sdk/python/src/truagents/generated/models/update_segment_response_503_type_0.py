from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_segment_response_503_type_0_error import (
    UpdateSegmentResponse503Type0Error,
)

T = TypeVar("T", bound="UpdateSegmentResponse503Type0")


@_attrs_define
class UpdateSegmentResponse503Type0:
    """
    Attributes:
        error (UpdateSegmentResponse503Type0Error):
    """

    error: UpdateSegmentResponse503Type0Error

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
        error = UpdateSegmentResponse503Type0Error(d.pop("error"))

        update_segment_response_503_type_0 = cls(
            error=error,
        )

        return update_segment_response_503_type_0
