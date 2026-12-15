from enum import StrEnum


class VerificationInboundRequestType2Channel(StrEnum):
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
