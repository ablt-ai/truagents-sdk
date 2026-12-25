from enum import StrEnum


class SegmentPatchSourceType3Type1(StrEnum):
    API = "api"
    EMAIL_RECEIVER = "email-receiver"
    FILE_UPLOAD = "file-upload"
    HUBSPOT = "hubspot"
    MAILCHIMP = "mailchimp"
    MANUAL = "manual"
    PHONE_API = "phone-api"
    SALESFORCE = "salesforce"
    SENDGRID = "sendgrid"
    SFTP = "sftp"

    def __str__(self) -> str:
        return str(self.value)
