from enum import StrEnum


class AddSegmentResponse503Type1Error(StrEnum):
    SEGMENT_SAVED_RECALCULATION_UNCONFIRMED = "segment_saved_recalculation_unconfirmed"

    def __str__(self) -> str:
        return str(self.value)
