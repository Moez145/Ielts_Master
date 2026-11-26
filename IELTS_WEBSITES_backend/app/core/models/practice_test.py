import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class practice_test(Base):
    __tablename__ = "practice_test"
    
    #primary_key
    title:Mapped[str|None]=mapped_column(String(255),nullable=False)
    description:Mapped[str|None]=mapped_column(String(255),nullable=False)
    text_type:Mapped[str|None]=mapped_column(String(100),nullable=False)
    difficulty:Mapped[str|None]=mapped_column(String(100),nullable=False)
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    duration_mintues:Mapped[int|None]=mapped_column(Integer,nullable=False)
    total_marks:Mapped[int|None]=mapped_column(Integer,nullable=False)
    is_published:Mapped[bool|None]=mapped_column(Boolean,default=True,nullable=False)
    version:Mapped[int|None]=mapped_column(Integer,default=1,nullable=False)
    created_by:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    created_at:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
    