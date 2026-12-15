from enum import StrEnum


class VerificationInboundRequestType1Channel(StrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
