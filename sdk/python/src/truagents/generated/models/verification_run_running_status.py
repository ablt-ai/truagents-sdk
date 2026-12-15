from enum import StrEnum


class VerificationRunRunningStatus(StrEnum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
