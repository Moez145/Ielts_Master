import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class study_plan_tasks(Base):
    __tablename__ ="study_plan_tasks"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    study_plan_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    title:Mapped[str|None]=mapped_column(String(255),nullable=True)
    description:Mapped[str|None]=mapped_column(String(255),nullable=True)
    skill:Mapped[str]=mapped_column(String,nullable=False)
    task_type:Mapped[str]=mapped_column(String,nullable=False)
    scheduled_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    estimated_minutes:Mapped[int]=mapped_column(Integer,nullable=False)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)    
    status:Mapped[str]=mapped_column(String(100),nullable=False)
    
    