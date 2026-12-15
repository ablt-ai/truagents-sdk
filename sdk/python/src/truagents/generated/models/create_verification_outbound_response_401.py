from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_verification_outbound_response_401_error import (
    CreateVerificationOutboundResponse401Error,
)

T = TypeVar("T", bound="CreateVerificationOutboundResponse401")


@_attrs_define
class CreateVerificationOutboundResponse401:
    """
    Attributes:
        error (CreateVerificationOutboundResponse401Error):
    """

    error: CreateVerificationOutboundResponse401Error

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
        error = CreateVerificationOutboundResponse401Error(d.pop("error"))

        create_verification_outbound_response_401 = cls(
            error=error,
        )

        return create_verification_outbound_response_401
