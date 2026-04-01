import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from app.core.database import Base


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_job_id = Column(String, ForeignKey("analysis_jobs.id"), nullable=False, unique=True)
    submitted_email_id = Column(String, ForeignKey("submitted_emails.id"), nullable=False, unique=True)

    risk_score = Column(String, nullable=False)
    severity = Column(String, nullable=False)
    verdict = Column(String, nullable=False)
    reasons = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
