from datetime import datetime
from pydantic import BaseModel


class ParsedEmailResponse(BaseModel):
    id: str
    submitted_email_id: str
    subject: str | None
    sender: str | None
    recipient: str | None
    body_text: str | None
    body_html: str | None
    urls: str | None
    domains: str | None
    ip_addresses: str | None
    headers: str | None
    attachments: str | None
    detected_language: str | None
    created_at: datetime

    class Config:
        from_attributes = True
