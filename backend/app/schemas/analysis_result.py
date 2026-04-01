from datetime import datetime
from pydantic import BaseModel


class AnalysisResultResponse(BaseModel):
    id: str
    analysis_job_id: str
    submitted_email_id: str
    risk_score: str
    severity: str
    verdict: str
    reasons: str | None
    created_at: datetime

    class Config:
        from_attributes = True
