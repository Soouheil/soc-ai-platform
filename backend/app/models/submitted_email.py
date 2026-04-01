import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, String, Text
from app.core.database import Base


class SubmittedEmail(Base):
    __tablename__ = "submitted_emails"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    original_filename = Column(String, nullable=False)
    stored_filename = Column(String, nullable=False)
    content_type = Column(String, nullable=False)
    file_path = Column(Text, nullable=False)
    status = Column(String, nullable=False, default="submitted")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
