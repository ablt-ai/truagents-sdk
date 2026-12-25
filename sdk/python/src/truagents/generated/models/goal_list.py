from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.named_lookup import NamedLookup


T = TypeVar("T", bound="GoalList")


@_attrs_define
class GoalList:
    """
    Attributes:
        goals (list[NamedLookup]):
        next_cursor (str | Unset):
    """

    goals: list[NamedLookup]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        goals = []
        for goals_item_data in self.goals:
            goals_item = goals_item_data.to_dict()
            goals.append(goals_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "goals": goals,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.named_lookup import NamedLookup  # noqa: PLC0415

        d = dict(src_dict)
        goals = []
        _goals = d.pop("goals")
        for goals_item_data in _goals:
            goals_item = NamedLookup.from_dict(goals_item_data)

            goals.append(goals_item)

        next_cursor = d.pop("next_cursor", UNSET)

        goal_list = cls(
            goals=goals,
            next_cursor=next_cursor,
        )

        return goal_list
