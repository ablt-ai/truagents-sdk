from enum import StrEnum


class CampaignLaunchScheduleRequestType(StrEnum):
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
