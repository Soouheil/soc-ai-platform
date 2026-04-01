import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Text, String
from app.core.database import Base


class ParsedEmail(Base):
    __tablename__ = "parsed_emails"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    submitted_email_id = Column(String, ForeignKey("submitted_emails.id"), nullable=False, unique=True)

    subject = Column(Text, nullable=True)
    sender = Column(Text, nullable=True)
    recipient = Column(Text, nullable=True)
    body_text = Column(Text, nullable=True)
    body_html = Column(Text, nullable=True)

    urls = Column(Text, nullable=True)
    domains = Column(Text, nullable=True)
    ip_addresses = Column(Text, nullable=True)
    headers = Column(Text, nullable=True)
    attachments = Column(Text, nullable=True)

    detected_language = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
