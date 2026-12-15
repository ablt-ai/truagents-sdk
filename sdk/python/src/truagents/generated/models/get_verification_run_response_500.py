from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_verification_run_response_500_error import (
    GetVerificationRunResponse500Error,
)

T = TypeVar("T", bound="GetVerificationRunResponse500")


@_attrs_define
class GetVerificationRunResponse500:
    """
    Attributes:
        error (GetVerificationRunResponse500Error):
    """

    error: GetVerificationRunResponse500Error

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
        error = GetVerificationRunResponse500Error(d.pop("error"))

        get_verification_run_response_500 = cls(
            error=error,
        )

        return get_verification_run_response_500
