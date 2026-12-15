from enum import StrEnum


class VerificationOutboundRequestType1Channel(StrEnum):
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
