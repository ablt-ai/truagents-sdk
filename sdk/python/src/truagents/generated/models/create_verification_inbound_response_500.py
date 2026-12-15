from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_verification_inbound_response_500_error import (
    CreateVerificationInboundResponse500Error,
)

T = TypeVar("T", bound="CreateVerificationInboundResponse500")


@_attrs_define
class CreateVerificationInboundResponse500:
    """
    Attributes:
        error (CreateVerificationInboundResponse500Error):
    """

    error: CreateVerificationInboundResponse500Error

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
        error = CreateVerificationInboundResponse500Error(d.pop("error"))

        create_verification_inbound_response_500 = cls(
            error=error,
        )

        return create_verification_inbound_response_500
