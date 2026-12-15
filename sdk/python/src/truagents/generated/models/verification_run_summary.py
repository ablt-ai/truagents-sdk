from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.verification_run_summary_channel import VerificationRunSummaryChannel
from ..models.verification_run_summary_direction import VerificationRunSummaryDirection
from ..models.verification_run_summary_status import VerificationRunSummaryStatus

T = TypeVar("T", bound="VerificationRunSummary")


@_attrs_define
class VerificationRunSummary:
    """
    Attributes:
        id (UUID):
        created_at (datetime.datetime): UTC timestamp. The list is newest first, then `id` descending.
        direction (VerificationRunSummaryDirection):
        channel (VerificationRunSummaryChannel):
        status (VerificationRunSummaryStatus):
    """

    id: UUID
    created_at: datetime.datetime
    direction: VerificationRunSummaryDirection
    channel: VerificationRunSummaryChannel
    status: VerificationRunSummaryStatus

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        created_at = self.created_at.isoformat()

        direction = self.direction.value

        channel = self.channel.value

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "created_at": created_at,
                "direction": direction,
                "channel": channel,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        direction = VerificationRunSummaryDirection(d.pop("direction"))

        channel = VerificationRunSummaryChannel(d.pop("channel"))

        status = VerificationRunSummaryStatus(d.pop("status"))

        verification_run_summary = cls(
            id=id,
            created_at=created_at,
            direction=direction,
            channel=channel,
            status=status,
        )

        return verification_run_summary
