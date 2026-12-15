from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.list_verification_runs_response_403_error import (
    ListVerificationRunsResponse403Error,
)

T = TypeVar("T", bound="ListVerificationRunsResponse403")


@_attrs_define
class ListVerificationRunsResponse403:
    """
    Attributes:
        error (ListVerificationRunsResponse403Error):
    """

    error: ListVerificationRunsResponse403Error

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
        error = ListVerificationRunsResponse403Error(d.pop("error"))

        list_verification_runs_response_403 = cls(
            error=error,
        )

        return list_verification_runs_response_403
