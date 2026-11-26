import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class study_goals(Base):
    __tablename__ ="study_goals"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    title:Mapped[str|None]=mapped_column(String(100),nullable=True)
    description:Mapped[str|None]=mapped_column(String(255),nullable=True)
    target_value:Mapped[str|None]=mapped_column(String(100),nullable=True)
    current_value:Mapped[str|None]=mapped_column(String(100),nullable=True)
    state_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    target_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    status:Mapped[bool]=mapped_column(Boolean,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=True)
    
    