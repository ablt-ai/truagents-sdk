from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.writer_detail_voice_type_1 import WriterDetailVoiceType1
from ..models.writer_detail_voice_type_2_type_1 import WriterDetailVoiceType2Type1
from ..models.writer_detail_voice_type_3_type_1 import WriterDetailVoiceType3Type1

T = TypeVar("T", bound="WriterDetail")


@_attrs_define
class WriterDetail:
    """
    Attributes:
        id (str):
        name (str):
        title (str):
        description (str):
        voice (None | WriterDetailVoiceType1 | WriterDetailVoiceType2Type1 | WriterDetailVoiceType3Type1):
        specialty_title (None | str):
        general_instructions (str):
        drafter_instructions (str):
        responder_instructions (str):
    """

    id: str
    name: str
    title: str
    description: str
    voice: (
        None
        | WriterDetailVoiceType1
        | WriterDetailVoiceType2Type1
        | WriterDetailVoiceType3Type1
    )
    specialty_title: None | str
    general_instructions: str
    drafter_instructions: str
    responder_instructions: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        title = self.title

        description = self.description

        voice: None | str
        if isinstance(self.voice, WriterDetailVoiceType1):
            voice = self.voice.value
        elif isinstance(self.voice, WriterDetailVoiceType2Type1):
            voice = self.voice.value
        elif isinstance(self.voice, WriterDetailVoiceType3Type1):
            voice = self.voice.value
        else:
            voice = self.voice

        specialty_title: None | str
        specialty_title = self.specialty_title

        general_instructions = self.general_instructions

        drafter_instructions = self.drafter_instructions

        responder_instructions = self.responder_instructions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "title": title,
                "description": description,
                "voice": voice,
                "specialty_title": specialty_title,
                "general_instructions": general_instructions,
                "drafter_instructions": drafter_instructions,
                "responder_instructions": responder_instructions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        title = d.pop("title")

        description = d.pop("description")

        def _parse_voice(
            data: object,
        ) -> (
            None
            | WriterDetailVoiceType1
            | WriterDetailVoiceType2Type1
            | WriterDetailVoiceType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voice_type_1 = WriterDetailVoiceType1(data)

                return voice_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voice_type_2_type_1 = WriterDetailVoiceType2Type1(data)

                return voice_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voice_type_3_type_1 = WriterDetailVoiceType3Type1(data)

                return voice_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | WriterDetailVoiceType1
                | WriterDetailVoiceType2Type1
                | WriterDetailVoiceType3Type1,
                data,
            )

        voice = _parse_voice(d.pop("voice"))

        def _parse_specialty_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        specialty_title = _parse_specialty_title(d.pop("specialty_title"))

        general_instructions = d.pop("general_instructions")

        drafter_instructions = d.pop("drafter_instructions")

        responder_instructions = d.pop("responder_instructions")

        writer_detail = cls(
            id=id,
            name=name,
            title=title,
            description=description,
            voice=voice,
            specialty_title=specialty_title,
            general_instructions=general_instructions,
            drafter_instructions=drafter_instructions,
            responder_instructions=responder_instructions,
        )

        return writer_detail
