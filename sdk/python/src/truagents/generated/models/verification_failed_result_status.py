from enum import StrEnum


class VerificationFailedResultStatus(StrEnum):
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)
