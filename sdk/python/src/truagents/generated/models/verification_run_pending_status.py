from enum import StrEnum


class VerificationRunPendingStatus(StrEnum):
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
