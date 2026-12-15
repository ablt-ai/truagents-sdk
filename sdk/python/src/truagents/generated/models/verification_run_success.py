from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.verification_run_success_status import VerificationRunSuccessStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.verification_failed_result import VerificationFailedResult
    from ..models.verification_success_result import VerificationSuccessResult


T = TypeVar("T", bound="VerificationRunSuccess")


@_attrs_define
class VerificationRunSuccess:
    """`success` means the run finished. It does not mean every result succeeded. `results` may be empty.

    Attributes:
        status (VerificationRunSuccessStatus):
        results (list[VerificationFailedResult | VerificationSuccessResult]):
        next_cursor (str | Unset): Opaque cursor for the next page of results. Omitted on the last page. A list cursor
            does not work here.
    """

    status: VerificationRunSuccessStatus
    results: list[VerificationFailedResult | VerificationSuccessResult]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.verification_success_result import VerificationSuccessResult  # noqa: PLC0415

        status = self.status.value

        results = []
        for results_item_data in self.results:
            results_item: dict[str, Any]
            if isinstance(results_item_data, VerificationSuccessResult):
                results_item = results_item_data.to_dict()
            else:
                results_item = results_item_data.to_dict()

            results.append(results_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "results": results,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verification_failed_result import VerificationFailedResult  # noqa: PLC0415
        from ..models.verification_success_result import VerificationSuccessResult  # noqa: PLC0415

        d = dict(src_dict)
        status = VerificationRunSuccessStatus(d.pop("status"))

        results = []
        _results = d.pop("results")
        for results_item_data in _results:

            def _parse_results_item(
                data: object,
            ) -> VerificationFailedResult | VerificationSuccessResult:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_verification_result_type_0 = (
                        VerificationSuccessResult.from_dict(data)
                    )

                    return componentsschemas_verification_result_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_verification_result_type_1 = (
                    VerificationFailedResult.from_dict(data)
                )

                return componentsschemas_verification_result_type_1

            results_item = _parse_results_item(results_item_data)

            results.append(results_item)

        next_cursor = d.pop("next_cursor", UNSET)

        verification_run_success = cls(
            status=status,
            results=results,
            next_cursor=next_cursor,
        )

        return verification_run_success
