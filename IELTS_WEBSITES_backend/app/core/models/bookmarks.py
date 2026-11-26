import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class bookmarks(Base):
    __tablename__="bookmarks"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),unique=True,default=uuid.uuid4,nullable=True)
    lesson_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),unique=True,default=uuid.uuid4,nullable=True)
    sample_answer_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),unique=True,default=uuid.uuid4)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)    