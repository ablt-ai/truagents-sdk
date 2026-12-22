from enum import StrEnum


class CampaignRunMetadataType(StrEnum):
    RUN = "run"
    SCHEDULE = "schedule"
    TEST_RUN = "test_run"
    TRIGGER = "trigger"

    def __str__(self) -> str:
        return str(self.value)
