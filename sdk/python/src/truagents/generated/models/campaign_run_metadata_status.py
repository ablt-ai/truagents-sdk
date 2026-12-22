from enum import StrEnum


class CampaignRunMetadataStatus(StrEnum):
    CANCELED = "canceled"
    FAILED = "failed"
    PROCESSING = "processing"
    QUEUED = "queued"
    RAG = "rag"
    SCHEDULED = "scheduled"
    SENDING_EMAILS = "sending_emails"
    SUCCESS = "success"
    WRITING_EMAILS = "writing_emails"

    def __str__(self) -> str:
        return str(self.value)
