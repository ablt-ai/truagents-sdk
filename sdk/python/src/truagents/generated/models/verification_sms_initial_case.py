from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_history_message import VerificationHistoryMessage
    from ..models.verification_sms_received import VerificationSmsReceived


T = TypeVar("T", bound="VerificationSmsInitialCase")


@_attrs_define
class VerificationSmsInitialCase:
    """Synthetic person for an initial inbound SMS. `received.channel` is `sms`, `received.type` is `inbound`, and
    `received` has no `subject`. `history` is allowed.

        Attributes:
            name (str):
            phone (str): Required when the run channel is `sms`.
            received (VerificationSmsReceived): Inbound message on an SMS run. `type` is `inbound` and `channel` is `sms`.
                Do not send `subject`.
            email (str | Unset): A single bare mailbox, such as avery.chen@example.com. No display name and no spaces.
            history (list[VerificationHistoryMessage] | Unset): Earlier messages you supply. Omit this field, including an
                empty array, when `parent_result_id` is set.
    """

    name: str
    phone: str
    received: VerificationSmsReceived
    email: str | Unset = UNSET
    history: list[VerificationHistoryMessage] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        phone = self.phone

        received = self.received.to_dict()

        email = self.email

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
                "phone": phone,
                "received": received,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_history_message import VerificationHistoryMessage  # noqa: PLC0415
        from ..models.verification_sms_received import VerificationSmsReceived  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        phone = d.pop("phone")

        received = VerificationSmsReceived.from_dict(d.pop("received"))

        email = d.pop("email", UNSET)

        _history = d.pop("history", UNSET)
        history: list[VerificationHistoryMessage] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = VerificationHistoryMessage.from_dict(history_item_data)

                history.append(history_item)

        verification_sms_initial_case = cls(
            name=name,
            phone=phone,
            received=received,
            email=email,
            history=history,
        )

        return verification_sms_initial_case
