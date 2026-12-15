from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_verification_run_response_404_error import (
    GetVerificationRunResponse404Error,
)

T = TypeVar("T", bound="GetVerificationRunResponse404")


@_attrs_define
class GetVerificationRunResponse404:
    """
    Attributes:
        error (GetVerificationRunResponse404Error):
    """

    error: GetVerificationRunResponse404Error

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
        error = GetVerificationRunResponse404Error(d.pop("error"))

        get_verification_run_response_404 = cls(
            error=error,
        )

        return get_verification_run_response_404
