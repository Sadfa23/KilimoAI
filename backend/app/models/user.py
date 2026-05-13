import uuid
from sqlalchemy import Column, String, DateTime, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import enum
from sqlalchemy.orm import relationship
from database import Base


class Language(str, enum.Enum):
    EN = "en"
    SW = "sw"


class Role(str, enum.Enum):
    FARMER = "farmer"
    SACCO = "sacco"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone_number = Column(String, unique=True, nullable=False, index=True)
    name = Column(String, nullable=True)
    language = Column(SAEnum(Language), nullable=False, default=Language.EN)
    role = Column(SAEnum(Role), nullable=False, default=Role.FARMER)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    
    farms = relationship("Farm", back_populates="owner", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User {self.phone_number} | {self.role}>"