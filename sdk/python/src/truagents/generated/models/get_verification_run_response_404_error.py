from enum import StrEnum


class GetVerificationRunResponse404Error(StrEnum):
    NOT_FOUND = "not_found"

    def __str__(self) -> str:
        return str(self.value)
