from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReviewerDetail")


@_attrs_define
class ReviewerDetail:
    """
    Attributes:
        id (str):
        title (str):
        reviewer_instructions (str):
    """

    id: str
    title: str
    reviewer_instructions: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        reviewer_instructions = self.reviewer_instructions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "reviewer_instructions": reviewer_instructions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        reviewer_instructions = d.pop("reviewer_instructions")

        reviewer_detail = cls(
            id=id,
            title=title,
            reviewer_instructions=reviewer_instructions,
        )

        return reviewer_detail
