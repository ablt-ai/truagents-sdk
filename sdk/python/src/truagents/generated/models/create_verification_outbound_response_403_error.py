from enum import StrEnum


class CreateVerificationOutboundResponse403Error(StrEnum):
    INSUFFICIENT_SCOPE = "insufficient_scope"
    ORGANIZATION_NOT_AUTHORIZED = "organization not authorized"

    def __str__(self) -> str:
        return str(self.value)
