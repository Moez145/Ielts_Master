import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class passages(Base):
    __tablename__="passages"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    group_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    question_text:Mapped[str]=mapped_column(String(255),nullable=False)
    question_type:Mapped[str]=mapped_column(String(255),nullable=False)
    marks:Mapped[float]=mapped_column(float,default=1,nullable=False)
    difficulty:Mapped[str]=mapped_column(String(20),nullable=True)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)
    metadata: Mapped[dict | None] = mapped_column("metadata", JSONB,nullable=True)
    explanation:Mapped[str]=mapped_column(String(255),nullable=False)
    is_active:Mapped[Boolean]=mapped_column(Boolean,default=True,nullable=False)
    version:Mapped[int]=mapped_column(Integer,default=1,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)