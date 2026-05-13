import uuid
from sqlalchemy import Column, String, Float, Integer, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from datetime import datetime, timezone

from database import Base
from sqlalchemy.orm import relationship

class Crop(Base):
    __tablename__ = "crops"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, unique=True, index=True)
    category = Column(String, nullable=True, index=True)  # e.g. cereal, legume, vegetable, fruit

    # Rainfall requirements (mm/year)
    rain_min_mm = Column(Float, nullable=True)
    rain_max_mm = Column(Float, nullable=True)

    # Temperature requirements (°C)
    temp_min_c = Column(Float, nullable=True)
    temp_max_c = Column(Float, nullable=True)

    # Altitude requirements (metres)
    altitude_min_m = Column(Float, nullable=True)
    altitude_max_m = Column(Float, nullable=True)

    # Soil requirements
    soil_types = Column(JSONB, nullable=True)   # e.g. ["loam", "clay-loam", "sandy-loam"]
    ph_min = Column(Float, nullable=True)
    ph_max = Column(Float, nullable=True)

    # Economics & planning
    weeks_to_harvest = Column(Integer, nullable=True)
    setup_cost_kes = Column(Float, nullable=True)       # cost per acre in KES
    yield_kg_per_acre = Column(Float, nullable=True)

    notes = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    
    market_prices = relationship("MarketPrice", back_populates="crop", cascade="all, delete-orphan")
    farm_plans = relationship("FarmPlan", back_populates="crop")

    def __repr__(self):
        return f"<Crop {self.name} | {self.category}>"