from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_verification_run_response_401_error import (
    GetVerificationRunResponse401Error,
)

T = TypeVar("T", bound="GetVerificationRunResponse401")


@_attrs_define
class GetVerificationRunResponse401:
    """
    Attributes:
        error (GetVerificationRunResponse401Error):
    """

    error: GetVerificationRunResponse401Error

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
        error = GetVerificationRunResponse401Error(d.pop("error"))

        get_verification_run_response_401 = cls(
            error=error,
        )

        return get_verification_run_response_401
