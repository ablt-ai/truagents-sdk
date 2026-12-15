from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_sms_received_channel import VerificationSmsReceivedChannel
from ..models.verification_sms_received_type import VerificationSmsReceivedType

T = TypeVar("T", bound="VerificationSmsReceived")


@_attrs_define
class VerificationSmsReceived:
    """Inbound message on an SMS run. `type` is `inbound` and `channel` is `sms`. Do not send `subject`.

    Attributes:
        id (str): Caller id for this message.
        timestamp (str): UTC timestamp with second precision, such as `2026-03-01T15:04:05Z`.
        channel (VerificationSmsReceivedChannel):
        type_ (VerificationSmsReceivedType):
        content (str):
    """

    id: str
    timestamp: str
    channel: VerificationSmsReceivedChannel
    type_: VerificationSmsReceivedType
    content: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        timestamp = self.timestamp

        channel = self.channel.value

        type_ = self.type_.value

        content = self.content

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        timestamp = d.pop("timestamp")

        channel = VerificationSmsReceivedChannel(d.pop("channel"))

        type_ = VerificationSmsReceivedType(d.pop("type"))

        content = d.pop("content")

        verification_sms_received = cls(
            id=id,
            timestamp=timestamp,
            channel=channel,
            type_=type_,
            content=content,
        )

        return verification_sms_received
