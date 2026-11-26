import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class passages(Base):
    __tablename__="passages"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    section_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    title:Mapped[str]=mapped_column(String(255),nullable=True)
    content:Mapped[str]=mapped_column(String(100),nullable=True)
    passage_type:Mapped[str]=mapped_column(String(255),nullable=True)
    word_cound:Mapped[int]=mapped_column(Integer,nullable=False)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_At:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)    
    