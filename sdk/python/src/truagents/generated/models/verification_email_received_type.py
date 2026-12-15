from enum import StrEnum


class VerificationEmailReceivedType(StrEnum):
    INBOUND = "inbound"

    def __str__(self) -> str:
        return str(self.value)
