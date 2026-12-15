from enum import StrEnum


class VerificationRunFailedError(StrEnum):
    BUDGET_DENIED = "budget_denied"
    PREPARATION_FAILED = "preparation_failed"

    def __str__(self) -> str:
        return str(self.value)
