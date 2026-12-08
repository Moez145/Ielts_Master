from datetime import datetime
import uuid
from sqlalchemy import Float, ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class sample_answers(Base):
    __tablename__="sample_answers"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    
    skill:Mapped[str]=mapped_column(String(30))
    task_type:Mapped[str]=mapped_column(String(50))
    title:Mapped[str]=mapped_column(String(255))
    answer_text:Mapped[str]=mapped_column(String(255))
    band_score:Mapped[Float]=mapped_column(Float,nullable=False)
    examiner_feedback:Mapped[str]=mapped_column(String(255))
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)