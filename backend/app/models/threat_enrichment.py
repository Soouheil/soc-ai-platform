import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from app.core.database import Base


class ThreatEnrichment(Base):
    __tablename__ = "threat_enrichments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    submitted_email_id = Column(String, ForeignKey("submitted_emails.id"), nullable=False, unique=True)

    domains = Column(Text, nullable=True)
    whois_data = Column(Text, nullable=True)
    suspicious_tlds = Column(Text, nullable=True)
    risky_urls = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
