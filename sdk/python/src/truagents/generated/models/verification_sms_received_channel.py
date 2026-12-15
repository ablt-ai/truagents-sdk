from enum import StrEnum


class VerificationSmsReceivedChannel(StrEnum):
    SMS = "sms"

    def __str__(self) -> str:
        return str(self.value)
