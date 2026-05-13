import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
import enum

from database import Base


class PlanStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class FarmPlan(Base):
    __tablename__ = "farm_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recommendation_id = Column(
        UUID(as_uuid=True),
        ForeignKey("recommendations.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    crop_id = Column(
        UUID(as_uuid=True),
        ForeignKey("crops.id", ondelete="RESTRICT"),  # don't delete crop if plans exist
        nullable=False,
        index=True
    )

    # e.g. [{"week": 1, "task": "Land preparation", "done": false},
    #        {"week": 2, "task": "Planting",          "done": false}]
    phase_checklist = Column(JSONB, nullable=False, default=list)

    # e.g. [{"name": "Farmers Choice", "location": "Nairobi", "contact": "+254..."}]
    input_suppliers = Column(JSONB, nullable=False, default=list)

    # e.g. [{"name": "Unga Group", "type": "processor", "contact": "+254..."}]
    buyers = Column(JSONB, nullable=False, default=list)

    status = Column(SAEnum(PlanStatus), nullable=False, default=PlanStatus.DRAFT)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    recommendation = relationship("Recommendation", back_populates="farm_plans")
    crop = relationship("Crop", back_populates="farm_plans")

    def __repr__(self):
        return f"<FarmPlan rec={self.recommendation_id} | crop={self.crop_id} | status={self.status}>"