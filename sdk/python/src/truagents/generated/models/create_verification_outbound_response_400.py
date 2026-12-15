from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_verification_outbound_response_400_error import (
    CreateVerificationOutboundResponse400Error,
)

T = TypeVar("T", bound="CreateVerificationOutboundResponse400")


@_attrs_define
class CreateVerificationOutboundResponse400:
    """
    Attributes:
        error (CreateVerificationOutboundResponse400Error):
    """

    error: CreateVerificationOutboundResponse400Error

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
        error = CreateVerificationOutboundResponse400Error(d.pop("error"))

        create_verification_outbound_response_400 = cls(
            error=error,
        )

        return create_verification_outbound_response_400
