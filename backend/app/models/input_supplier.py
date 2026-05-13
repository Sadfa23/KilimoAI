import uuid
from sqlalchemy import Column, String, Integer, DateTime, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB
from geoalchemy2 import Geometry
from datetime import datetime, timezone

from database import Base


class InputSupplier(Base):
    __tablename__ = "input_suppliers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, index=True)
    location = Column(Geometry(geometry_type="POINT", srid=4326), nullable=True)
    sub_location = Column(String, nullable=True)

    # e.g. ["maize seeds", "fertilizer", "pesticides"]
    crops_stocked = Column(JSONB, nullable=False, default=list)

    phone = Column(String, nullable=True)

    # 1 = small agro-dealer, 2 = mid-size, 3 = large distributor
    tier = Column(Integer, nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    __table_args__ = (
        Index("idx_input_suppliers_location", "location", postgresql_using="gist"),
    )

    def __repr__(self):
        return f"<InputSupplier {self.name} | tier={self.tier} | {self.sub_location}>"