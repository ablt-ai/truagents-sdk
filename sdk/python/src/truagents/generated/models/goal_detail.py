from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GoalDetail")


@_attrs_define
class GoalDetail:
    """
    Attributes:
        id (str):
        name (str):
        instructions (str):
        created_at (datetime.datetime):
    """

    id: str
    name: str
    instructions: str
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        instructions = self.instructions

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "instructions": instructions,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        instructions = d.pop("instructions")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        goal_detail = cls(
            id=id,
            name=name,
            instructions=instructions,
            created_at=created_at,
        )

        return goal_detail
