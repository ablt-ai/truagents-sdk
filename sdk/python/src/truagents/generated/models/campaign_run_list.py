from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.campaign_run_metadata import CampaignRunMetadata


T = TypeVar("T", bound="CampaignRunList")


@_attrs_define
class CampaignRunList:
    """
    Attributes:
        runs (list[CampaignRunMetadata]):
        next_cursor (str | Unset): Opaque continuation. Omitted on the last page.
    """

    runs: list[CampaignRunMetadata]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        runs = []
        for runs_item_data in self.runs:
            runs_item = runs_item_data.to_dict()
            runs.append(runs_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "runs": runs,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_run_metadata import CampaignRunMetadata  # noqa: PLC0415

        d = dict(src_dict)
        runs = []
        _runs = d.pop("runs")
        for runs_item_data in _runs:
            runs_item = CampaignRunMetadata.from_dict(runs_item_data)

            runs.append(runs_item)

        next_cursor = d.pop("next_cursor", UNSET)

        campaign_run_list = cls(
            runs=runs,
            next_cursor=next_cursor,
        )

        return campaign_run_list
