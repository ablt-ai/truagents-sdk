from enum import StrEnum


class CampaignLaunchImmediateRequestType(StrEnum):
    RUN = "run"
    TEST_RUN = "test_run"

    def __str__(self) -> str:
        return str(self.value)
