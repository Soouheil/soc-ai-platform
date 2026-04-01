from datetime import datetime
from pydantic import BaseModel


class AnalysisJobResponse(BaseModel):
    id: str
    submitted_email_id: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
