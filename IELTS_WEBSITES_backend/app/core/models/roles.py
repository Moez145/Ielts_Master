import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class roles(Base):
    __tablename__ ="roles"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,nullable=False)
    name:Mapped[str|None]=mapped_column(String(255),unique=True,nullable=False)
    description:Mapped[str|None]=mapped_column(String(255),nullable=True)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)