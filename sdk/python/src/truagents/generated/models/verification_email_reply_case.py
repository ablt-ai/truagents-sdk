from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_email_received import VerificationEmailReceived


T = TypeVar("T", bound="VerificationEmailReplyCase")


@_attrs_define
class VerificationEmailReplyCase:
    """Synthetic person for an email reply. Do not send `history`, including an empty array.

    Attributes:
        name (str):
        email (str): A single bare mailbox, such as avery.chen@example.com. No display name and no spaces.
        received (VerificationEmailReceived): Inbound message on an email run. `type` is `inbound` and `channel` is
            `email`. `subject` is optional.
        phone (str | Unset): Required when the run channel is `sms`.
    """

    name: str
    email: str
    received: VerificationEmailReceived
    phone: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email

        received = self.received.to_dict()

        phone = self.phone

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "email": email,
                "received": received,
            }
        )
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_email_received import VerificationEmailReceived  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        email = d.pop("email")

        received = VerificationEmailReceived.from_dict(d.pop("received"))

        phone = d.pop("phone", UNSET)

        verification_email_reply_case = cls(
            name=name,
            email=email,
            received=received,
            phone=phone,
        )

        return verification_email_reply_case
