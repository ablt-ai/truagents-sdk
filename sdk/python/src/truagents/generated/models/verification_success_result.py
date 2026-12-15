from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.verification_success_result_status import VerificationSuccessResultStatus

if TYPE_CHECKING:
    from ..models.verification_generated_outcome import VerificationGeneratedOutcome


T = TypeVar("T", bound="VerificationSuccessResult")


@_attrs_define
class VerificationSuccessResult:
    """Generated content for this pair. Email includes `subject` and `body`; SMS includes `body`.

    Attributes:
        id (UUID): Result id. Use this as `parent_result_id` on a later inbound reply.
        row_id (UUID): Stable id of this row occurrence in the run.
        column_id (UUID): Stable id of this instruction occurrence in the run.
        status (VerificationSuccessResultStatus):
        outcome (VerificationGeneratedOutcome): Generated email (`subject` and `body`) or SMS (`body`).
    """

    id: UUID
    row_id: UUID
    column_id: UUID
    status: VerificationSuccessResultStatus
    outcome: VerificationGeneratedOutcome

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        row_id = str(self.row_id)

        column_id = str(self.column_id)

        status = self.status.value

        outcome = self.outcome.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "row_id": row_id,
                "column_id": column_id,
                "status": status,
                "outcome": outcome,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_generated_outcome import VerificationGeneratedOutcome  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        row_id = UUID(d.pop("row_id"))

        column_id = UUID(d.pop("column_id"))

        status = VerificationSuccessResultStatus(d.pop("status"))

        outcome = VerificationGeneratedOutcome.from_dict(d.pop("outcome"))

        verification_success_result = cls(
            id=id,
            row_id=row_id,
            column_id=column_id,
            status=status,
            outcome=outcome,
        )

        return verification_success_result
