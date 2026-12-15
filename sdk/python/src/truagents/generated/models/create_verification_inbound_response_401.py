from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_verification_inbound_response_401_error import (
    CreateVerificationInboundResponse401Error,
)

T = TypeVar("T", bound="CreateVerificationInboundResponse401")


@_attrs_define
class CreateVerificationInboundResponse401:
    """
    Attributes:
        error (CreateVerificationInboundResponse401Error):
    """

    error: CreateVerificationInboundResponse401Error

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
        error = CreateVerificationInboundResponse401Error(d.pop("error"))

        create_verification_inbound_response_401 = cls(
            error=error,
        )

        return create_verification_inbound_response_401
