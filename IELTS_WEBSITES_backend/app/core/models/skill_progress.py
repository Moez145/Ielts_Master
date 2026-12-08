import uuid
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy import Column,String,Boolean,DateTime,Integer,Float
from sqlalchemy import Float
from sqlalchemy.dialects.postgresql import UUID

class skill_progress(Base):
    __tablename__ ="skill_progress"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,nullable=False)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    skill:Mapped[str|None]=mapped_column(String(100),nullable=True)
    current_band:Mapped[Float]=mapped_column(Float,default=0.0,nullable=False)
    target_band:Mapped[Float]=mapped_column(Float,default=5.0,nullable=False)
    total_practice_sessions:Mapped[Integer]=mapped_column(Integer,nullable=True)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    