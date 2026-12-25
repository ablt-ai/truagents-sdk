from enum import StrEnum


class AddSegmentResponse503Type0Error(StrEnum):
    SERVER_ERROR = "server_error"

    def __str__(self) -> str:
        return str(self.value)
