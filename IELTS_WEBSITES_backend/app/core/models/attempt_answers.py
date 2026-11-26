import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class attempt_answers(Base):
    __tablename__="attempt_answers"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    section_attempt_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    question_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    submitted_answer: Mapped[dict | None] = mapped_column(
            "metadata",
            JSONB,
            nullable=True
        )
    is_correct:Mapped[bool]=mapped_column(Boolean,nullable=False)
    marks_awarded:Mapped[float]=mapped_column(float,nullable=False)
    answered_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)