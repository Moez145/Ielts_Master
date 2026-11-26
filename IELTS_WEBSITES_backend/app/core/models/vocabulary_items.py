import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class vocabulary_items(Base):
    __tablename__ ="vocabulary_items"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    word:Mapped[str]=mapped_column(String(255),nullable=False)
    defination:Mapped[str]=mapped_column(String(255),nullable=False)
    example_sentence:Mapped[str]=mapped_column(String(255),nullable=False)
    pronunciation:Mapped[str]=mapped_column(String(255),nullable=False)
    difficulty:Mapped[str]=mapped_column(String(30),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    