import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class grammer_topics(Base):
    __tablename__ ="grammer_topics"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    title:Mapped[str|None]=mapped_column(String(255),nullable=False)
    description:Mapped[str|None]=mapped_column(String(255),nullable=False)
    content:Mapped[str|None]=mapped_column(String(255),nullable=False)
    difficulty:Mapped[str|None]=mapped_column(String(30),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)