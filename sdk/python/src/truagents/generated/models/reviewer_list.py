from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.titled_lookup import TitledLookup


T = TypeVar("T", bound="ReviewerList")


@_attrs_define
class ReviewerList:
    """
    Attributes:
        reviewers (list[TitledLookup]):
        next_cursor (str | Unset):
    """

    reviewers: list[TitledLookup]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        reviewers = []
        for reviewers_item_data in self.reviewers:
            reviewers_item = reviewers_item_data.to_dict()
            reviewers.append(reviewers_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reviewers": reviewers,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.titled_lookup import TitledLookup  # noqa: PLC0415

        d = dict(src_dict)
        reviewers = []
        _reviewers = d.pop("reviewers")
        for reviewers_item_data in _reviewers:
            reviewers_item = TitledLookup.from_dict(reviewers_item_data)

            reviewers.append(reviewers_item)

        next_cursor = d.pop("next_cursor", UNSET)

        reviewer_list = cls(
            reviewers=reviewers,
            next_cursor=next_cursor,
        )

        return reviewer_list
