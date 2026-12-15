from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_cell_failure_error import VerificationCellFailureError

T = TypeVar("T", bound="VerificationCellFailure")


@_attrs_define
class VerificationCellFailure:
    """The pair did not produce a message.

    Attributes:
        error (VerificationCellFailureError):
    """

    error: VerificationCellFailureError

    def to_dict(self) -> dict[str, Any]:
        error = self.error.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = VerificationCellFailureError(d.pop("error"))

        verification_cell_failure = cls(
            error=error,
        )

        return verification_cell_failure
