import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class lessons(Base):
    __tablename__="lessons"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    module_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=True)
    model_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=True)
    title:Mapped[str]=mapped_column(String(255))
    lesson_type:Mapped[str]=mapped_column(String(50))
    content:Mapped[str]=mapped_column(String(255))
    duration_minutes:Mapped[int]=mapped_column(Integer,nullable=False)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)
    is_published:Mapped[bool]=mapped_column(Boolean,default=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    