from enum import StrEnum


class SegmentListSegmentsItemStatus(StrEnum):
    FAILED = "failed"
    NOT_CALCULATED = "not_calculated"
    PROCESSING = "processing"
    QUEUED = "queued"
    SUCCESS = "success"

    def __str__(self) -> str:
        return str(self.value)
