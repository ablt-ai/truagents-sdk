from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_run_pending_status import VerificationRunPendingStatus

T = TypeVar("T", bound="VerificationRunPending")


@_attrs_define
class VerificationRunPending:
    """
    Attributes:
        status (VerificationRunPendingStatus):
    """

    status: VerificationRunPendingStatus

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = VerificationRunPendingStatus(d.pop("status"))

        verification_run_pending = cls(
            status=status,
        )

        return verification_run_pending
