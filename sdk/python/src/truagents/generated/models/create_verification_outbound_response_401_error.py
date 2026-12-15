from enum import StrEnum


class CreateVerificationOutboundResponse401Error(StrEnum):
    INVALID_TOKEN = "invalid_token"

    def __str__(self) -> str:
        return str(self.value)
