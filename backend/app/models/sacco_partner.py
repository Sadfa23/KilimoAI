import uuid
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from database import Base


class SaccoPartner(Base):
    __tablename__ = "sacco_partners"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, unique=True, index=True)
    contact_phone = Column(String, nullable=True)
    county = Column(String, nullable=True, index=True)
    api_webhook = Column(String, nullable=True)       # webhook URL to push loan decisions
    active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    loan_assessments = relationship("LoanAssessment", back_populates="sacco", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<SaccoPartner {self.name} | {self.county} | active={self.active}>"