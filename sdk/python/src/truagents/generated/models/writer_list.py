from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.titled_lookup import TitledLookup


T = TypeVar("T", bound="WriterList")


@_attrs_define
class WriterList:
    """
    Attributes:
        writers (list[TitledLookup]):
        next_cursor (str | Unset):
    """

    writers: list[TitledLookup]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        writers = []
        for writers_item_data in self.writers:
            writers_item = writers_item_data.to_dict()
            writers.append(writers_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "writers": writers,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.titled_lookup import TitledLookup  # noqa: PLC0415

        d = dict(src_dict)
        writers = []
        _writers = d.pop("writers")
        for writers_item_data in _writers:
            writers_item = TitledLookup.from_dict(writers_item_data)

            writers.append(writers_item)

        next_cursor = d.pop("next_cursor", UNSET)

        writer_list = cls(
            writers=writers,
            next_cursor=next_cursor,
        )

        return writer_list
