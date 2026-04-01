from datetime import datetime
from pydantic import BaseModel


class EmailSubmitResponse(BaseModel):
    message: str
    email_id: str
    job_id: str
    status: str


class SubmittedEmailResponse(BaseModel):
    id: str
    original_filename: str
    content_type: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
