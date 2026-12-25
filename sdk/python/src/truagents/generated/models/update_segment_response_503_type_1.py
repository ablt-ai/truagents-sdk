from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_segment_response_503_type_1_error import (
    UpdateSegmentResponse503Type1Error,
)

T = TypeVar("T", bound="UpdateSegmentResponse503Type1")


@_attrs_define
class UpdateSegmentResponse503Type1:
    """
    Attributes:
        id (str):
        error (UpdateSegmentResponse503Type1Error):
    """

    id: str
    error: UpdateSegmentResponse503Type1Error

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        error = self.error.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        error = UpdateSegmentResponse503Type1Error(d.pop("error"))

        update_segment_response_503_type_1 = cls(
            id=id,
            error=error,
        )

        return update_segment_response_503_type_1
