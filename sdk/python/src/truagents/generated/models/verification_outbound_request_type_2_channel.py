from enum import StrEnum


class VerificationOutboundRequestType2Channel(StrEnum):
    EMAIL = "email"
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
