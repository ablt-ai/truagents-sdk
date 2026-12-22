from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.contacts_skipped_contact import ContactsSkippedContact


T = TypeVar("T", bound="ContactsBatchResponse")


@_attrs_define
class ContactsBatchResponse:
    """
    Attributes:
        error (str): Empty string on success.
        processed_count (int):
        skipped_count (int):
        skipped (list[ContactsSkippedContact]):
    """

    error: str
    processed_count: int
    skipped_count: int
    skipped: list[ContactsSkippedContact]

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        processed_count = self.processed_count

        skipped_count = self.skipped_count

        skipped = []
        for skipped_item_data in self.skipped:
            skipped_item = skipped_item_data.to_dict()
            skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
                "processed_count": processed_count,
                "skipped_count": skipped_count,
                "skipped": skipped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contacts_skipped_contact import ContactsSkippedContact  # noqa: PLC0415

        d = dict(src_dict)
        error = d.pop("error")

        processed_count = d.pop("processed_count")

        skipped_count = d.pop("skipped_count")

        skipped = []
        _skipped = d.pop("skipped")
        for skipped_item_data in _skipped:
            skipped_item = ContactsSkippedContact.from_dict(skipped_item_data)

            skipped.append(skipped_item)

        contacts_batch_response = cls(
            error=error,
            processed_count=processed_count,
            skipped_count=skipped_count,
            skipped=skipped,
        )

        return contacts_batch_response
