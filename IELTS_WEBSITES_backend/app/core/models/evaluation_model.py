import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class evaluation_model(Base):
    __tablename__ ="evaluation_model"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    model_name:Mapped[str|None]=mapped_column(String(255),nullable=True)
    provider:Mapped[str|None]=mapped_column(String(100),nullable=True)
    model_version:Mapped[str|None]=mapped_column(String(100),nullable=True)
    evaluation_type:Mapped[str|None]=mapped_column(String(50),nullable=True)
    is_active:Mapped[Boolean]=mapped_column(Boolean,default=True,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)