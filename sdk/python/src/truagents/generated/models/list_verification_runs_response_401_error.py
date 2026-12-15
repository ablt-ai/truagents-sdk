from enum import StrEnum


class ListVerificationRunsResponse401Error(StrEnum):
    INVALID_TOKEN = "invalid_token"

    def __str__(self) -> str:
        return str(self.value)
