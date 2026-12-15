from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_email_received import VerificationEmailReceived
    from ..models.verification_history_message import VerificationHistoryMessage


T = TypeVar("T", bound="VerificationEmailInitialCase")


@_attrs_define
class VerificationEmailInitialCase:
    """Synthetic person for an initial inbound email. `received.channel` is `email` and `received.type` is `inbound`.
    `history` is allowed.

        Attributes:
            name (str):
            email (str): A single bare mailbox, such as avery.chen@example.com. No display name and no spaces.
            received (VerificationEmailReceived): Inbound message on an email run. `type` is `inbound` and `channel` is
                `email`. `subject` is optional.
            phone (str | Unset): Required when the run channel is `sms`.
            history (list[VerificationHistoryMessage] | Unset): Earlier messages you supply. Omit this field, including an
                empty array, when `parent_result_id` is set.
    """

    name: str
    email: str
    received: VerificationEmailReceived
    phone: str | Unset = UNSET
    history: list[VerificationHistoryMessage] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email

        received = self.received.to_dict()

        phone = self.phone

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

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
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_email_received import VerificationEmailReceived  # noqa: PLC0415
        from ..models.verification_history_message import VerificationHistoryMessage  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        email = d.pop("email")

        received = VerificationEmailReceived.from_dict(d.pop("received"))

        phone = d.pop("phone", UNSET)

        _history = d.pop("history", UNSET)
        history: list[VerificationHistoryMessage] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = VerificationHistoryMessage.from_dict(history_item_data)

                history.append(history_item)

        verification_email_initial_case = cls(
            name=name,
            email=email,
            received=received,
            phone=phone,
            history=history,
        )

        return verification_email_initial_case
