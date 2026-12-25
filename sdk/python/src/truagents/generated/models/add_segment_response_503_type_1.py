from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.add_segment_response_503_type_1_error import (
    AddSegmentResponse503Type1Error,
)

T = TypeVar("T", bound="AddSegmentResponse503Type1")


@_attrs_define
class AddSegmentResponse503Type1:
    """
    Attributes:
        id (str):
        error (AddSegmentResponse503Type1Error):
    """

    id: str
    error: AddSegmentResponse503Type1Error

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

        error = AddSegmentResponse503Type1Error(d.pop("error"))

        add_segment_response_503_type_1 = cls(
            id=id,
            error=error,
        )

        return add_segment_response_503_type_1
