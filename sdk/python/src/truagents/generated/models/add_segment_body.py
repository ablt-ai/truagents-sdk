from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.segment_patch_source_type_1 import SegmentPatchSourceType1
from ..models.segment_patch_source_type_2_type_1 import SegmentPatchSourceType2Type1
from ..models.segment_patch_source_type_3_type_1 import SegmentPatchSourceType3Type1
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddSegmentBody")


@_attrs_define
class AddSegmentBody:
    """
    Attributes:
        name (str): Unique ignoring case. After trimming: 1–1,024 UTF-8 bytes.
        org_slug (str | Unset): Active linked organization. Omit for the designated default.
        eligibility (str | Unset): Empty string clears. Use organization or global variables. HAS_TAG accepts an exact
            contact tag ID or a unique case-insensitive title in this organization; saved references use IDs. Limit: 16 KiB
            before and after conversion, 512 significant tokens, 1,024 UTF-8 bytes per token including quotes, eight levels
            of parentheses and 1 MiB per expanded comparison.
        source (None | SegmentPatchSourceType1 | SegmentPatchSourceType2Type1 | SegmentPatchSourceType3Type1 | Unset):
            Send null to clear.
    """

    name: str
    org_slug: str | Unset = UNSET
    eligibility: str | Unset = UNSET
    source: (
        None
        | SegmentPatchSourceType1
        | SegmentPatchSourceType2Type1
        | SegmentPatchSourceType3Type1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        org_slug = self.org_slug

        eligibility = self.eligibility

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, SegmentPatchSourceType1):
            source = self.source.value
        elif isinstance(self.source, SegmentPatchSourceType2Type1):
            source = self.source.value
        elif isinstance(self.source, SegmentPatchSourceType3Type1):
            source = self.source.value
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug
        if eligibility is not UNSET:
            field_dict["eligibility"] = eligibility
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        org_slug = d.pop("org_slug", UNSET)

        eligibility = d.pop("eligibility", UNSET)

        def _parse_source(
            data: object,
        ) -> (
            None
            | SegmentPatchSourceType1
            | SegmentPatchSourceType2Type1
            | SegmentPatchSourceType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_1 = SegmentPatchSourceType1(data)

                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_2_type_1 = SegmentPatchSourceType2Type1(data)

                return source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_3_type_1 = SegmentPatchSourceType3Type1(data)

                return source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SegmentPatchSourceType1
                | SegmentPatchSourceType2Type1
                | SegmentPatchSourceType3Type1
                | Unset,
                data,
            )

        source = _parse_source(d.pop("source", UNSET))

        add_segment_body = cls(
            name=name,
            org_slug=org_slug,
            eligibility=eligibility,
            source=source,
        )

        add_segment_body.additional_properties = d
        return add_segment_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
