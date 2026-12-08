import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy import Float
from sqlalchemy.orm import Mapped,mapped_column

class study_plans(Base):
    __tablename__ ="study_plans"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    title:Mapped[str|None]=mapped_column(String(255),nullable=True)
    description:Mapped[str|None]=mapped_column(String(255),nullable=True)
    start_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    end_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    target_band:Mapped[Float|None] =mapped_column(Float,nullable=True)
    status:Mapped[bool]=mapped_column(Boolean,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=True)
    
    