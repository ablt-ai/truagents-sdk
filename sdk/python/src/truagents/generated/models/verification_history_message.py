from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_history_message_channel import (
    VerificationHistoryMessageChannel,
)
from ..models.verification_history_message_type import VerificationHistoryMessageType
from ..types import UNSET, Unset

T = TypeVar("T", bound="VerificationHistoryMessage")


@_attrs_define
class VerificationHistoryMessage:
    """Earlier message supplied on a case. `channel` is `email` or `sms`. `type` is `inbound` or `outbound`. `subject` is
    optional, including on email history.

        Attributes:
            id (str): Caller id for this message.
            timestamp (str): UTC timestamp with second precision, such as `2026-03-01T15:04:05Z`.
            channel (VerificationHistoryMessageChannel):
            type_ (VerificationHistoryMessageType):
            content (str):
            subject (str | Unset): Email subject. Do not send `subject` on an SMS `received` message.
    """

    id: str
    timestamp: str
    channel: VerificationHistoryMessageChannel
    type_: VerificationHistoryMessageType
    content: str
    subject: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        timestamp = self.timestamp

        channel = self.channel.value

        type_ = self.type_.value

        content = self.content

        subject = self.subject

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "timestamp": timestamp,
                "channel": channel,
                "type": type_,
                "content": content,
            }
        )
        if subject is not UNSET:
            field_dict["subject"] = subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        timestamp = d.pop("timestamp")

        channel = VerificationHistoryMessageChannel(d.pop("channel"))

        type_ = VerificationHistoryMessageType(d.pop("type"))

        content = d.pop("content")

        subject = d.pop("subject", UNSET)

        verification_history_message = cls(
            id=id,
            timestamp=timestamp,
            channel=channel,
            type_=type_,
            content=content,
            subject=subject,
        )

        return verification_history_message
