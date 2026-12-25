from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.campaign_patch_channel import CampaignPatchChannel
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddCampaignBody")


@_attrs_define
class AddCampaignBody:
    """
    Attributes:
        name (str): Collapse whitespace, remove other characters outside printable ASCII and trim. Result: 1–255
            characters, unique in this organization.
        org_slug (str | Unset): Active linked organization. Omit for the designated default.
        channel (CampaignPatchChannel | Unset): Phone requires writer_id.
        is_active (bool | Unset):
        is_responder_active (bool | Unset):
        use_communication_history (bool | Unset):
        is_default_responder (bool | Unset): Promotion activates the responder and replaces any other default in this
            organization and channel. Requires an active responder, goal and writer, plus a reviewer for email or SMS and
            template_id for email.
        instructions (str | Unset):
        is_static (bool | Unset): Manual email and SMS require nonblank static_content. Manual email also requires a
            nonblank static_subject.
        static_content (str | Unset):
        drafter_instructions (str | Unset):
        static_subject (str | Unset): Nonblank email subject: at most 200 UTF-16 code units including surrounding
            whitespace.
        static_preheader (str | Unset):
        responder_instructions (str | Unset):
        goal_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting campaign
            remains valid.
        writer_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting campaign
            remains valid.
        reviewer_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting campaign
            remains valid.
        template_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting campaign
            remains valid.
        responder_template_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting
            campaign remains valid.
        segment_id (None | str | Unset): ID in the selected organization. Send null to clear if the resulting campaign
            remains valid.
    """

    name: str
    org_slug: str | Unset = UNSET
    channel: CampaignPatchChannel | Unset = UNSET
    is_active: bool | Unset = UNSET
    is_responder_active: bool | Unset = UNSET
    use_communication_history: bool | Unset = UNSET
    is_default_responder: bool | Unset = UNSET
    instructions: str | Unset = UNSET
    is_static: bool | Unset = UNSET
    static_content: str | Unset = UNSET
    drafter_instructions: str | Unset = UNSET
    static_subject: str | Unset = UNSET
    static_preheader: str | Unset = UNSET
    responder_instructions: str | Unset = UNSET
    goal_id: None | str | Unset = UNSET
    writer_id: None | str | Unset = UNSET
    reviewer_id: None | str | Unset = UNSET
    template_id: None | str | Unset = UNSET
    responder_template_id: None | str | Unset = UNSET
    segment_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        org_slug = self.org_slug

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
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

        goal_id: None | str | Unset
        if isinstance(self.goal_id, Unset):
            goal_id = UNSET
        else:
            goal_id = self.goal_id

        writer_id: None | str | Unset
        if isinstance(self.writer_id, Unset):
            writer_id = UNSET
        else:
            writer_id = self.writer_id

        reviewer_id: None | str | Unset
        if isinstance(self.reviewer_id, Unset):
            reviewer_id = UNSET
        else:
            reviewer_id = self.reviewer_id

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        else:
            template_id = self.template_id

        responder_template_id: None | str | Unset
        if isinstance(self.responder_template_id, Unset):
            responder_template_id = UNSET
        else:
            responder_template_id = self.responder_template_id

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        else:
            segment_id = self.segment_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if org_slug is not UNSET:
            field_dict["org_slug"] = org_slug
        if channel is not UNSET:
            field_dict["channel"] = channel
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_responder_active is not UNSET:
            field_dict["is_responder_active"] = is_responder_active
        if use_communication_history is not UNSET:
            field_dict["use_communication_history"] = use_communication_history
        if is_default_responder is not UNSET:
            field_dict["is_default_responder"] = is_default_responder
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if is_static is not UNSET:
            field_dict["is_static"] = is_static
        if static_content is not UNSET:
            field_dict["static_content"] = static_content
        if drafter_instructions is not UNSET:
            field_dict["drafter_instructions"] = drafter_instructions
        if static_subject is not UNSET:
            field_dict["static_subject"] = static_subject
        if static_preheader is not UNSET:
            field_dict["static_preheader"] = static_preheader
        if responder_instructions is not UNSET:
            field_dict["responder_instructions"] = responder_instructions
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if writer_id is not UNSET:
            field_dict["writer_id"] = writer_id
        if reviewer_id is not UNSET:
            field_dict["reviewer_id"] = reviewer_id
        if template_id is not UNSET:
            field_dict["template_id"] = template_id
        if responder_template_id is not UNSET:
            field_dict["responder_template_id"] = responder_template_id
        if segment_id is not UNSET:
            field_dict["segment_id"] = segment_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        org_slug = d.pop("org_slug", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: CampaignPatchChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = CampaignPatchChannel(_channel)

        is_active = d.pop("is_active", UNSET)

        is_responder_active = d.pop("is_responder_active", UNSET)

        use_communication_history = d.pop("use_communication_history", UNSET)

        is_default_responder = d.pop("is_default_responder", UNSET)

        instructions = d.pop("instructions", UNSET)

        is_static = d.pop("is_static", UNSET)

        static_content = d.pop("static_content", UNSET)

        drafter_instructions = d.pop("drafter_instructions", UNSET)

        static_subject = d.pop("static_subject", UNSET)

        static_preheader = d.pop("static_preheader", UNSET)

        responder_instructions = d.pop("responder_instructions", UNSET)

        def _parse_goal_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal_id = _parse_goal_id(d.pop("goal_id", UNSET))

        def _parse_writer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        writer_id = _parse_writer_id(d.pop("writer_id", UNSET))

        def _parse_reviewer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reviewer_id = _parse_reviewer_id(d.pop("reviewer_id", UNSET))

        def _parse_template_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template_id = _parse_template_id(d.pop("template_id", UNSET))

        def _parse_responder_template_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        responder_template_id = _parse_responder_template_id(
            d.pop("responder_template_id", UNSET)
        )

        def _parse_segment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_id = _parse_segment_id(d.pop("segment_id", UNSET))

        add_campaign_body = cls(
            name=name,
            org_slug=org_slug,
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

        add_campaign_body.additional_properties = d
        return add_campaign_body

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
