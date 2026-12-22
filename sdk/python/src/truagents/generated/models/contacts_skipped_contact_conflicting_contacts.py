from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contacts_skipped_contact_conflicting_contacts_batch_email_duplicate_type_0 import (
        ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0,
    )
    from ..models.contacts_skipped_contact_conflicting_contacts_batch_phone_duplicate_type_0 import (
        ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0,
    )
    from ..models.contacts_skipped_contact_conflicting_contacts_email_match_type_0 import (
        ContactsSkippedContactConflictingContactsEmailMatchType0,
    )
    from ..models.contacts_skipped_contact_conflicting_contacts_phone_match_type_0 import (
        ContactsSkippedContactConflictingContactsPhoneMatchType0,
    )


T = TypeVar("T", bound="ContactsSkippedContactConflictingContacts")


@_attrs_define
class ContactsSkippedContactConflictingContacts:
    """
    Attributes:
        email_match (ContactsSkippedContactConflictingContactsEmailMatchType0 | None | Unset):
        phone_match (ContactsSkippedContactConflictingContactsPhoneMatchType0 | None | Unset):
        batch_email_duplicate (ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0 | None | Unset):
        batch_phone_duplicate (ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0 | None | Unset):
    """

    email_match: (
        ContactsSkippedContactConflictingContactsEmailMatchType0 | None | Unset
    ) = UNSET
    phone_match: (
        ContactsSkippedContactConflictingContactsPhoneMatchType0 | None | Unset
    ) = UNSET
    batch_email_duplicate: (
        ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0 | None | Unset
    ) = UNSET
    batch_phone_duplicate: (
        ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0 | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contacts_skipped_contact_conflicting_contacts_batch_email_duplicate_type_0 import (
            ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_batch_phone_duplicate_type_0 import (
            ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_email_match_type_0 import (
            ContactsSkippedContactConflictingContactsEmailMatchType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_phone_match_type_0 import (
            ContactsSkippedContactConflictingContactsPhoneMatchType0,  # noqa: PLC0415
        )

        email_match: dict[str, Any] | None | Unset
        if isinstance(self.email_match, Unset):
            email_match = UNSET
        elif isinstance(
            self.email_match, ContactsSkippedContactConflictingContactsEmailMatchType0
        ):
            email_match = self.email_match.to_dict()
        else:
            email_match = self.email_match

        phone_match: dict[str, Any] | None | Unset
        if isinstance(self.phone_match, Unset):
            phone_match = UNSET
        elif isinstance(
            self.phone_match, ContactsSkippedContactConflictingContactsPhoneMatchType0
        ):
            phone_match = self.phone_match.to_dict()
        else:
            phone_match = self.phone_match

        batch_email_duplicate: dict[str, Any] | None | Unset
        if isinstance(self.batch_email_duplicate, Unset):
            batch_email_duplicate = UNSET
        elif isinstance(
            self.batch_email_duplicate,
            ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0,
        ):
            batch_email_duplicate = self.batch_email_duplicate.to_dict()
        else:
            batch_email_duplicate = self.batch_email_duplicate

        batch_phone_duplicate: dict[str, Any] | None | Unset
        if isinstance(self.batch_phone_duplicate, Unset):
            batch_phone_duplicate = UNSET
        elif isinstance(
            self.batch_phone_duplicate,
            ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0,
        ):
            batch_phone_duplicate = self.batch_phone_duplicate.to_dict()
        else:
            batch_phone_duplicate = self.batch_phone_duplicate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email_match is not UNSET:
            field_dict["email_match"] = email_match
        if phone_match is not UNSET:
            field_dict["phone_match"] = phone_match
        if batch_email_duplicate is not UNSET:
            field_dict["batch_email_duplicate"] = batch_email_duplicate
        if batch_phone_duplicate is not UNSET:
            field_dict["batch_phone_duplicate"] = batch_phone_duplicate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contacts_skipped_contact_conflicting_contacts_batch_email_duplicate_type_0 import (
            ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_batch_phone_duplicate_type_0 import (
            ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_email_match_type_0 import (
            ContactsSkippedContactConflictingContactsEmailMatchType0,  # noqa: PLC0415
        )
        from ..models.contacts_skipped_contact_conflicting_contacts_phone_match_type_0 import (
            ContactsSkippedContactConflictingContactsPhoneMatchType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_email_match(
            data: object,
        ) -> ContactsSkippedContactConflictingContactsEmailMatchType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                email_match_type_0 = (
                    ContactsSkippedContactConflictingContactsEmailMatchType0.from_dict(
                        data
                    )
                )

                return email_match_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ContactsSkippedContactConflictingContactsEmailMatchType0 | None | Unset,
                data,
            )

        email_match = _parse_email_match(d.pop("email_match", UNSET))

        def _parse_phone_match(
            data: object,
        ) -> ContactsSkippedContactConflictingContactsPhoneMatchType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                phone_match_type_0 = (
                    ContactsSkippedContactConflictingContactsPhoneMatchType0.from_dict(
                        data
                    )
                )

                return phone_match_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ContactsSkippedContactConflictingContactsPhoneMatchType0 | None | Unset,
                data,
            )

        phone_match = _parse_phone_match(d.pop("phone_match", UNSET))

        def _parse_batch_email_duplicate(
            data: object,
        ) -> (
            ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                batch_email_duplicate_type_0 = ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0.from_dict(
                    data
                )

                return batch_email_duplicate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ContactsSkippedContactConflictingContactsBatchEmailDuplicateType0
                | None
                | Unset,
                data,
            )

        batch_email_duplicate = _parse_batch_email_duplicate(
            d.pop("batch_email_duplicate", UNSET)
        )

        def _parse_batch_phone_duplicate(
            data: object,
        ) -> (
            ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                batch_phone_duplicate_type_0 = ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0.from_dict(
                    data
                )

                return batch_phone_duplicate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ContactsSkippedContactConflictingContactsBatchPhoneDuplicateType0
                | None
                | Unset,
                data,
            )

        batch_phone_duplicate = _parse_batch_phone_duplicate(
            d.pop("batch_phone_duplicate", UNSET)
        )

        contacts_skipped_contact_conflicting_contacts = cls(
            email_match=email_match,
            phone_match=phone_match,
            batch_email_duplicate=batch_email_duplicate,
            batch_phone_duplicate=batch_phone_duplicate,
        )

        contacts_skipped_contact_conflicting_contacts.additional_properties = d
        return contacts_skipped_contact_conflicting_contacts

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
