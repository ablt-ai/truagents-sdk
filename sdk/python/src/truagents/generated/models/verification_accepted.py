from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.verification_accepted_status import VerificationAcceptedStatus

T = TypeVar("T", bound="VerificationAccepted")


@_attrs_define
class VerificationAccepted:
    """
    Attributes:
        id (UUID):
        status (VerificationAcceptedStatus):
    """

    id: UUID
    status: VerificationAcceptedStatus

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = VerificationAcceptedStatus(d.pop("status"))

        verification_accepted = cls(
            id=id,
            status=status,
        )

        return verification_accepted
