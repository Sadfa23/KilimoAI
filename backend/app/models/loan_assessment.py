import uuid
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum as SAEnum, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
import enum

from database import Base


class LoanStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    DISBURSED = "disbursed"


class LoanAssessment(Base):
    __tablename__ = "loan_assessments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    farm_id = Column(
        UUID(as_uuid=True),
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    sacco_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sacco_partners.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    land_score = Column(Integer, nullable=False, default=0)

    # e.g. {
    #   "soil_quality": 25,
    #   "rainfall_reliability": 20,
    #   "market_access": 15,
    #   "farm_size": 18,
    #   "altitude_suitability": 22
    # }
    score_breakdown = Column(JSONB, nullable=False, default=dict)

    recommended_loan_kes = Column(Float, nullable=True)
    status = Column(SAEnum(LoanStatus), nullable=False, default=LoanStatus.PENDING)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    __table_args__ = (
        CheckConstraint("land_score >= 0 AND land_score <= 100", name="check_loan_land_score_range"),
    )

    # Relationships
    farm = relationship("Farm", back_populates="loan_assessments")
    sacco = relationship("SaccoPartner", back_populates="loan_assessments")

    def __repr__(self):
        return f"<LoanAssessment farm={self.farm_id} | score={self.land_score} | status={self.status}>"