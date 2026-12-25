from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.template_detail_provider import TemplateDetailProvider

T = TypeVar("T", bound="TemplateDetail")


@_attrs_define
class TemplateDetail:
    """
    Attributes:
        id (str):
        name (str):
        provider (TemplateDetailProvider):
        html (str):
    """

    id: str
    name: str
    provider: TemplateDetailProvider
    html: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        provider = self.provider.value

        html = self.html

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "provider": provider,
                "html": html,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        provider = TemplateDetailProvider(d.pop("provider"))

        html = d.pop("html")

        template_detail = cls(
            id=id,
            name=name,
            provider=provider,
            html=html,
        )

        return template_detail
