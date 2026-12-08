import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Float,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Float
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class attempt_results(Base):
    __tablename__ ="attempt_results"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    attempt_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),unique=True,default=uuid.uuid4)
    listening_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)
    speaking_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)
    writing_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)
    reading_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)
    overall_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)  
    total_correct_answer:Mapped[Integer]=mapped_column(Integer,default=0,nullable=False)
    evaluation_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)