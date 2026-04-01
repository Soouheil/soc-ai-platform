
from datetime import datetime
from pydantic import BaseModel


class ThreatEnrichmentResponse(BaseModel):
    id: str
    submitted_email_id: str
    domains: str | None
    whois_data: str | None
    suspicious_tlds: str | None
    risky_urls: str | None
    created_at: datetime

    class Config:
        from_attributes = True
