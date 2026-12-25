from enum import StrEnum


class WriterDetailVoiceType3Type1(StrEnum):
    ALLOY = "alloy"
    ASH = "ash"
    BALLAD = "ballad"
    CEDAR = "cedar"
    CORAL = "coral"
    ECHO = "echo"
    FABLE = "fable"
    GLEAM = "gleam"
    MARIN = "marin"
    MERIDIAN = "meridian"
    NOVA = "nova"
    ONYX = "onyx"
    SAGE = "sage"
    SHIMMER = "shimmer"
    VERSE = "verse"

    def __str__(self) -> str:
        return str(self.value)
