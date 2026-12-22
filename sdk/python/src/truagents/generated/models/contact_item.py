from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contact_item_data import ContactItemData


T = TypeVar("T", bound="ContactItem")


@_attrs_define
class ContactItem:
    """
    Attributes:
        email (str | Unset): Trimmed and lowercased. Not required. A phone-only item is valid.
        phone (str | Unset): Coerced toward E.164, US default.
        name (str | Unset):
        timezone (str | Unset): IANA name or `utc`.
        data (ContactItemData | Unset): Custom attributes.
    """

    email: str | Unset = UNSET
    phone: str | Unset = UNSET
    name: str | Unset = UNSET
    timezone: str | Unset = UNSET
    data: ContactItemData | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        phone = self.phone

        name = self.name

        timezone = self.timezone

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if name is not UNSET:
            field_dict["name"] = name
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact_item_data import ContactItemData  # noqa: PLC0415

        d = dict(src_dict)
        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        name = d.pop("name", UNSET)

        timezone = d.pop("timezone", UNSET)

        _data = d.pop("data", UNSET)
        data: ContactItemData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = ContactItemData.from_dict(_data)

        contact_item = cls(
            email=email,
            phone=phone,
            name=name,
            timezone=timezone,
            data=data,
        )

        return contact_item
