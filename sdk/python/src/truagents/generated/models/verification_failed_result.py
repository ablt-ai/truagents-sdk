from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.verification_failed_result_status import VerificationFailedResultStatus

if TYPE_CHECKING:
    from ..models.verification_cell_failure import VerificationCellFailure


T = TypeVar("T", bound="VerificationFailedResult")


@_attrs_define
class VerificationFailedResult:
    """This pair did not produce a message.

    Attributes:
        id (UUID): Result id. A failed result cannot be used as `parent_result_id`. A failed parent is rejected.
        row_id (UUID): Stable id of this row occurrence in the run.
        column_id (UUID): Stable id of this instruction occurrence in the run.
        status (VerificationFailedResultStatus):
        outcome (VerificationCellFailure): The pair did not produce a message.
    """

    id: UUID
    row_id: UUID
    column_id: UUID
    status: VerificationFailedResultStatus
    outcome: VerificationCellFailure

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
        from ..models.verification_cell_failure import VerificationCellFailure  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        row_id = UUID(d.pop("row_id"))

        column_id = UUID(d.pop("column_id"))

        status = VerificationFailedResultStatus(d.pop("status"))

        outcome = VerificationCellFailure.from_dict(d.pop("outcome"))

        verification_failed_result = cls(
            id=id,
            row_id=row_id,
            column_id=column_id,
            status=status,
            outcome=outcome,
        )

        return verification_failed_result
