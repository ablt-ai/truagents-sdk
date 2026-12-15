from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_verification_run_response_403_error import (
    GetVerificationRunResponse403Error,
)

T = TypeVar("T", bound="GetVerificationRunResponse403")


@_attrs_define
class GetVerificationRunResponse403:
    """
    Attributes:
        error (GetVerificationRunResponse403Error):
    """

    error: GetVerificationRunResponse403Error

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
        error = GetVerificationRunResponse403Error(d.pop("error"))

        get_verification_run_response_403 = cls(
            error=error,
        )

        return get_verification_run_response_403
