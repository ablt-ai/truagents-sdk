from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.list_verification_runs_response_401_error import (
    ListVerificationRunsResponse401Error,
)

T = TypeVar("T", bound="ListVerificationRunsResponse401")


@_attrs_define
class ListVerificationRunsResponse401:
    """
    Attributes:
        error (ListVerificationRunsResponse401Error):
    """

    error: ListVerificationRunsResponse401Error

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
        error = ListVerificationRunsResponse401Error(d.pop("error"))

        list_verification_runs_response_401 = cls(
            error=error,
        )

        return list_verification_runs_response_401
