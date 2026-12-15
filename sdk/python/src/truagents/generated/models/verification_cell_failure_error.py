from enum import StrEnum


class VerificationCellFailureError(StrEnum):
    GENERATION_FAILED = "generation_failed"
    PREPARATION_FAILED = "preparation_failed"

    def __str__(self) -> str:
        return str(self.value)
