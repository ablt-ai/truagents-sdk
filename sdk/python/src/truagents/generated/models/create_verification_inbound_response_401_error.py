from enum import StrEnum


class CreateVerificationInboundResponse401Error(StrEnum):
    INVALID_TOKEN = "invalid_token"

    def __str__(self) -> str:
        return str(self.value)
