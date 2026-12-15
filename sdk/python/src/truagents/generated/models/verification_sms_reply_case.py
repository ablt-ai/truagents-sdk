from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_sms_received import VerificationSmsReceived


T = TypeVar("T", bound="VerificationSmsReplyCase")


@_attrs_define
class VerificationSmsReplyCase:
    """Synthetic person for an SMS reply. Do not send `history`, including an empty array, and do not send `subject` on
    `received`.

        Attributes:
            name (str):
            phone (str): Required when the run channel is `sms`.
            received (VerificationSmsReceived): Inbound message on an SMS run. `type` is `inbound` and `channel` is `sms`.
                Do not send `subject`.
            email (str | Unset): A single bare mailbox, such as avery.chen@example.com. No display name and no spaces.
    """

    name: str
    phone: str
    received: VerificationSmsReceived
    email: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        phone = self.phone

        received = self.received.to_dict()

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "phone": phone,
                "received": received,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_sms_received import VerificationSmsReceived  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        phone = d.pop("phone")

        received = VerificationSmsReceived.from_dict(d.pop("received"))

        email = d.pop("email", UNSET)

        verification_sms_reply_case = cls(
            name=name,
            phone=phone,
            received=received,
            email=email,
        )

        return verification_sms_reply_case
