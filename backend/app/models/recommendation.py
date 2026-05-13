import uuid
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    farm_id = Column(UUID(as_uuid=True), ForeignKey("farms.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # Ranked list of crops with scores and reasoning
    # e.g. [{"crop_id": "...", "crop_name": "Maize", "score": 87, "reasons": ["good rainfall", "ideal altitude"]}]
    ranked_crops = Column(JSONB, nullable=False, default=list)

    land_potential_score = Column(Integer, nullable=False, default=0)
    season = Column(String, nullable=True)    # e.g. "long_rains_2024", "short_rains_2024"
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    # Constraints
    __table_args__ = (
        CheckConstraint("land_potential_score >= 0 AND land_potential_score <= 100", name="check_land_score_range"),
    )

    # Relationships
    farm = relationship("Farm", back_populates="recommendations")
    user = relationship("User", back_populates="recommendations")
    farm_plans = relationship("FarmPlan", back_populates="recommendation", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Recommendation farm={self.farm_id} | score={self.land_potential_score} | season={self.season}>"