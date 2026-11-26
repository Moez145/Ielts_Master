import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class tags(Base):
    __tablename__="tags"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    name:Mapped[str]=mapped_column(String(100),unique=True,nullable=False)
    slug:Mapped[str]=mapped_column(String(120),unique=True,nullable=False)
    description:Mapped[str]=mapped_column(String(120),nullable=False)
    created_at:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)