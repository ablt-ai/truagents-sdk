from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.segment_detail_status import SegmentDetailStatus

T = TypeVar("T", bound="SegmentDetail")


@_attrs_define
class SegmentDetail:
    """
    Attributes:
        id (str):
        name (str):
        status (SegmentDetailStatus):
        created_at (datetime.datetime):
        eligibility (str):
        source (None | str):
        calculated_at (datetime.datetime | None):
        calculation_error (str):
        total_contacts_count (int):
        email_contacts_count (int):
        sms_contacts_count (int):
        phone_contacts_count (int):
    """

    id: str
    name: str
    status: SegmentDetailStatus
    created_at: datetime.datetime
    eligibility: str
    source: None | str
    calculated_at: datetime.datetime | None
    calculation_error: str
    total_contacts_count: int
    email_contacts_count: int
    sms_contacts_count: int
    phone_contacts_count: int

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        status = self.status.value

        created_at = self.created_at.isoformat()

        eligibility = self.eligibility

        source: None | str
        source = self.source

        calculated_at: None | str
        if isinstance(self.calculated_at, datetime.datetime):
            calculated_at = self.calculated_at.isoformat()
        else:
            calculated_at = self.calculated_at

        calculation_error = self.calculation_error

        total_contacts_count = self.total_contacts_count

        email_contacts_count = self.email_contacts_count

        sms_contacts_count = self.sms_contacts_count

        phone_contacts_count = self.phone_contacts_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "created_at": created_at,
                "eligibility": eligibility,
                "source": source,
                "calculated_at": calculated_at,
                "calculation_error": calculation_error,
                "total_contacts_count": total_contacts_count,
                "email_contacts_count": email_contacts_count,
                "sms_contacts_count": sms_contacts_count,
                "phone_contacts_count": phone_contacts_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        status = SegmentDetailStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        eligibility = d.pop("eligibility")

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        def _parse_calculated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                calculated_at_type_0 = datetime.datetime.fromisoformat(data)

                return calculated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        calculated_at = _parse_calculated_at(d.pop("calculated_at"))

        calculation_error = d.pop("calculation_error")

        total_contacts_count = d.pop("total_contacts_count")

        email_contacts_count = d.pop("email_contacts_count")

        sms_contacts_count = d.pop("sms_contacts_count")

        phone_contacts_count = d.pop("phone_contacts_count")

        segment_detail = cls(
            id=id,
            name=name,
            status=status,
            created_at=created_at,
            eligibility=eligibility,
            source=source,
            calculated_at=calculated_at,
            calculation_error=calculation_error,
            total_contacts_count=total_contacts_count,
            email_contacts_count=email_contacts_count,
            sms_contacts_count=sms_contacts_count,
            phone_contacts_count=phone_contacts_count,
        )

        return segment_detail
