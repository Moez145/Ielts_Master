import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class question_answer_keys(Base):
    __tablename__="question_answer_keys"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    question_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    correct_answer:Mapped[JSONB]=mapped_column(nullable=False)
    acceptable_answers:Mapped[JSONB]=mapped_column(nullable=True)
    marking_rule:Mapped[JSONB]=mapped_column(nullable=True)
    case_sensitive:Mapped[Boolean]=mapped_column(Boolean,default=False)
    explanation:Mapped[str]=mapped_column(String(255),nullable=False)
    version:Mapped[int]=mapped_column(Integer,default=True)
    is_active:Mapped[Boolean]=mapped_column(Boolean,default=True)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)