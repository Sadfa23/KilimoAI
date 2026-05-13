import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
import enum

from database import Base


class PriceType(str, enum.Enum):
    LOCAL = "local"
    EXPORT = "export"


class MarketPrice(Base):
    __tablename__ = "market_prices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    crop_id = Column(UUID(as_uuid=True), ForeignKey("crops.id", ondelete="CASCADE"), nullable=False, index=True)
    price_kes_per_kg = Column(Float, nullable=False)
    market_name = Column(String, nullable=False, index=True)
    price_type = Column(SAEnum(PriceType), nullable=False, default=PriceType.LOCAL)
    recorded_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationship back to Crop
    crop = relationship("Crop", back_populates="market_prices")

    def __repr__(self):
        return f"<MarketPrice {self.market_name} | {self.price_kes_per_kg} KES/kg | {self.price_type}>"