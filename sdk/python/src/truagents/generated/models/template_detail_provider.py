from enum import StrEnum


class TemplateDetailProvider(StrEnum):
    MAILCHIMP = "mailchimp"
    SENDGRID = "sendgrid"
    TRUAGENTS = "truagents"

    def __str__(self) -> str:
        return str(self.value)
