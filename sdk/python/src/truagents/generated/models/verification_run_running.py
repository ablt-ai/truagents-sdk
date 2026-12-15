from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_run_running_status import VerificationRunRunningStatus

T = TypeVar("T", bound="VerificationRunRunning")


@_attrs_define
class VerificationRunRunning:
    """
    Attributes:
        status (VerificationRunRunningStatus):
    """

    status: VerificationRunRunningStatus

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
        status = VerificationRunRunningStatus(d.pop("status"))

        verification_run_running = cls(
            status=status,
        )

        return verification_run_running
