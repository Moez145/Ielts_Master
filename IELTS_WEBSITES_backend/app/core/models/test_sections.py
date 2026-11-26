import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class test_section(Base):
    __tablename__="test_section"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    test_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    section_type:Mapped[str]=mapped_column(String(30),nullable=True)
    title:Mapped[str]=mapped_column(String(255),nullable=True)
    instruction:Mapped[str]=mapped_column(String(255),nullable=True)
    duration_minutes:Mapped[int]=mapped_column(Integer,nullable=True)
    total_marks:Mapped[int]=mapped_column(Integer,nullable=True)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)  