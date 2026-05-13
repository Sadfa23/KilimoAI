import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from datetime import datetime, timezone

from database import Base


class Farm(Base):
    __tablename__ = "farms"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    location = Column(Geometry(geometry_type="POINT", srid=4326), nullable=True)
    area_acres = Column(Float, nullable=True)
    altitude_m = Column(Float, nullable=True)
    sub_location = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    owner = relationship("User", back_populates="farms")
    loan_assessments = relationship("LoanAssessment", back_populates="farm", cascade="all, delete-orphan")
    
    # Relationship to recommendation
    recommendations = relationship("Recommendation", back_populates="farm", cascade="all, delete-orphan")
    def __repr__(self):
        return f"<Farm {self.id} | owner={self.user_id}>"