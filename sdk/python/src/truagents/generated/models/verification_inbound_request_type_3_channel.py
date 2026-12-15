from enum import StrEnum


class VerificationInboundRequestType3Channel(StrEnum):
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
