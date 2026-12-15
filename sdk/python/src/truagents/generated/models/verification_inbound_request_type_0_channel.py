from enum import StrEnum


class VerificationInboundRequestType0Channel(StrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
