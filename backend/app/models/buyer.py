import uuid
from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from datetime import datetime, timezone

from database import Base


class Buyer(Base):
    __tablename__ = "buyers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, index=True)

    # e.g. "processor", "exporter", "retailer", "cooperative", "individual"
    type = Column(String, nullable=False, index=True)

    phone = Column(String, nullable=True)

    # e.g. ["maize", "beans", "tomatoes"]
    crops_bought = Column(JSONB, nullable=False, default=list)

    county = Column(String, nullable=True, index=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    def __repr__(self):
        return f"<Buyer {self.name} | {self.type} | {self.county}>"