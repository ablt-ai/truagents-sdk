from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_run_failed_error import VerificationRunFailedError
from ..models.verification_run_failed_status import VerificationRunFailedStatus

T = TypeVar("T", bound="VerificationRunFailed")


@_attrs_define
class VerificationRunFailed:
    """The run failed. There is no `results` array.

    Attributes:
        status (VerificationRunFailedStatus):
        error (VerificationRunFailedError):
    """

    status: VerificationRunFailedStatus
    error: VerificationRunFailedError

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        error = self.error.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = VerificationRunFailedStatus(d.pop("status"))

        error = VerificationRunFailedError(d.pop("error"))

        verification_run_failed = cls(
            status=status,
            error=error,
        )

        return verification_run_failed
