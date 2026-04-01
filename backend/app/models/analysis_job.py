import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String
from app.core.database import Base


class AnalysisJob(Base):
    __tablename__ = "analysis_jobs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    submitted_email_id = Column(String, ForeignKey("submitted_emails.id"), nullable=False)
    status = Column(String, nullable=False, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
