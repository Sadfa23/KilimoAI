import uuid
from sqlalchemy import Column, DateTime, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB
from geoalchemy2 import Geometry
from datetime import datetime, timezone

from database import Base


class ClimateCache(Base):
    __tablename__ = "climate_cache"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    location = Column(Geometry(geometry_type="POINT", srid=4326), nullable=False)
    data = Column(JSONB, nullable=False, default=dict)
    fetched_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)

    __table_args__ = (
        Index("idx_climate_cache_location", "location", postgresql_using="gist"),
    )

    def __repr__(self):
        return f"<ClimateCache id={self.id} expires={self.expires_at}>"