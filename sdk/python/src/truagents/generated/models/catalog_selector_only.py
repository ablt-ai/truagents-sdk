from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CatalogSelectorOnly")


@_attrs_define
class CatalogSelectorOnly:
    """An empty object or an organization selector without writable fields.

    Attributes:
        org_slug (str | Unset):
    """

    org_slug: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        org_slug = self.org_slug

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_slug = d.pop("org_slug", UNSET)

        catalog_selector_only = cls(
            org_slug=org_slug,
        )

        return catalog_selector_only
