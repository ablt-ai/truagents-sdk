from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contact_item import ContactItem


T = TypeVar("T", bound="ContactsBatchRequest")


@_attrs_define
class ContactsBatchRequest:
    """
    Attributes:
        items (list[ContactItem]):
        org_slug (str | Unset): Organization slug. Omit to use the credential's default organization.
    """

    items: list[ContactItem]
    org_slug: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        org_slug = self.org_slug

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
            }
        )
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact_item import ContactItem  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ContactItem.from_dict(items_item_data)

            items.append(items_item)

        org_slug = d.pop("org_slug", UNSET)

        contacts_batch_request = cls(
            items=items,
            org_slug=org_slug,
        )

        return contacts_batch_request
