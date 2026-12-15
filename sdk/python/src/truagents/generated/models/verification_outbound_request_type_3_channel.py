from enum import StrEnum


class VerificationOutboundRequestType3Channel(StrEnum):
    EMAIL = "email"
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
