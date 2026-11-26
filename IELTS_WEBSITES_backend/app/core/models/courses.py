import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class courses(Base):
    __tablename__ ="courses"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    title:Mapped[str]=mapped_column(String(255),nullable=False)
    description:Mapped[str]=mapped_column(String(255),nullable=False)
    category:Mapped[str]=mapped_column(String(100),nullable=False)
    difficulty:Mapped[str]=mapped_column(String(30),nullable=False)
    thumbnail_url:Mapped[str]=mapped_column(String(255),nullable=False)
    is_published:Mapped[bool]=mapped_column(Boolean,default=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)