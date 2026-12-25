from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.campaign_detail_channel import CampaignDetailChannel

T = TypeVar("T", bound="CampaignDetail")


@_attrs_define
class CampaignDetail:
    """
    Attributes:
        id (str):
        created_at (datetime.datetime):
        name (str):
        channel (CampaignDetailChannel):
        is_active (bool):
        is_responder_active (bool):
        use_communication_history (bool):
        is_default_responder (bool):
        instructions (str):
        is_static (bool):
        static_content (str):
        drafter_instructions (str):
        static_subject (str):
        static_preheader (str):
        responder_instructions (str):
        goal_id (None | str): ID in the selected organization. Send null to clear if the resulting campaign remains
            valid.
        writer_id (None | str): ID in the selected organization. Send null to clear if the resulting campaign remains
            valid.
        reviewer_id (None | str): ID in the selected organization. Send null to clear if the resulting campaign remains
            valid.
        template_id (None | str): ID in the selected organization. Send null to clear if the resulting campaign remains
            valid.
        responder_template_id (None | str): ID in the selected organization. Send null to clear if the resulting
            campaign remains valid.
        segment_id (None | str): ID in the selected organization. Send null to clear if the resulting campaign remains
            valid.
    """

    id: str
    created_at: datetime.datetime
    name: str
    channel: CampaignDetailChannel
    is_active: bool
    is_responder_active: bool
    use_communication_history: bool
    is_default_responder: bool
    instructions: str
    is_static: bool
    static_content: str
    drafter_instructions: str
    static_subject: str
    static_preheader: str
    responder_instructions: str
    goal_id: None | str
    writer_id: None | str
    reviewer_id: None | str
    template_id: None | str
    responder_template_id: None | str
    segment_id: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at.isoformat()

        name = self.name

        channel = self.channel.value

        is_active = self.is_active

        is_responder_active = self.is_responder_active

        use_communication_history = self.use_communication_history

        is_default_responder = self.is_default_responder

        instructions = self.instructions

        is_static = self.is_static

        static_content = self.static_content

        drafter_instructions = self.drafter_instructions

        static_subject = self.static_subject

        static_preheader = self.static_preheader

        responder_instructions = self.responder_instructions

        goal_id: None | str
        goal_id = self.goal_id

        writer_id: None | str
        writer_id = self.writer_id

        reviewer_id: None | str
        reviewer_id = self.reviewer_id

        template_id: None | str
        template_id = self.template_id

        responder_template_id: None | str
        responder_template_id = self.responder_template_id

        segment_id: None | str
        segment_id = self.segment_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "created_at": created_at,
                "name": name,
                "channel": channel,
                "is_active": is_active,
                "is_responder_active": is_responder_active,
                "use_communication_history": use_communication_history,
                "is_default_responder": is_default_responder,
                "instructions": instructions,
                "is_static": is_static,
                "static_content": static_content,
                "drafter_instructions": drafter_instructions,
                "static_subject": static_subject,
                "static_preheader": static_preheader,
                "responder_instructions": responder_instructions,
                "goal_id": goal_id,
                "writer_id": writer_id,
                "reviewer_id": reviewer_id,
                "template_id": template_id,
                "responder_template_id": responder_template_id,
                "segment_id": segment_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        name = d.pop("name")

        channel = CampaignDetailChannel(d.pop("channel"))

        is_active = d.pop("is_active")

        is_responder_active = d.pop("is_responder_active")

        use_communication_history = d.pop("use_communication_history")

        is_default_responder = d.pop("is_default_responder")

        instructions = d.pop("instructions")

        is_static = d.pop("is_static")

        static_content = d.pop("static_content")

        drafter_instructions = d.pop("drafter_instructions")

        static_subject = d.pop("static_subject")

        static_preheader = d.pop("static_preheader")

        responder_instructions = d.pop("responder_instructions")

        def _parse_goal_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        goal_id = _parse_goal_id(d.pop("goal_id"))

        def _parse_writer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        writer_id = _parse_writer_id(d.pop("writer_id"))

        def _parse_reviewer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reviewer_id = _parse_reviewer_id(d.pop("reviewer_id"))

        def _parse_template_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template_id = _parse_template_id(d.pop("template_id"))

        def _parse_responder_template_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        responder_template_id = _parse_responder_template_id(
            d.pop("responder_template_id")
        )

        def _parse_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_id = _parse_segment_id(d.pop("segment_id"))

        campaign_detail = cls(
            id=id,
            created_at=created_at,
            name=name,
            channel=channel,
            is_active=is_active,
            is_responder_active=is_responder_active,
            use_communication_history=use_communication_history,
            is_default_responder=is_default_responder,
            instructions=instructions,
            is_static=is_static,
            static_content=static_content,
            drafter_instructions=drafter_instructions,
            static_subject=static_subject,
            static_preheader=static_preheader,
            responder_instructions=responder_instructions,
            goal_id=goal_id,
            writer_id=writer_id,
            reviewer_id=reviewer_id,
            template_id=template_id,
            responder_template_id=responder_template_id,
            segment_id=segment_id,
        )

        return campaign_detail
