from enum import StrEnum


class VerificationEmailReceivedChannel(StrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
