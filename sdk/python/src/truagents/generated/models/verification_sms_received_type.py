from enum import StrEnum


class VerificationSmsReceivedType(StrEnum):
    INBOUND = "inbound"

    def __str__(self) -> str:
        return str(self.value)
