from enum import StrEnum


class VerificationAcceptedStatus(StrEnum):
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
