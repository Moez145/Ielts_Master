import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class recommendations(Base):
    __tablename__ = "recommendations"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    skill:Mapped[str|None]=mapped_column(String(100),nullable=True)
    title:Mapped[str|None]=mapped_column(String(100),nullable=True)
    description:Mapped[str|None]=mapped_column(String(255),nullable=True)
    recommendation_date:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    priority:Mapped[str|None]=mapped_column(String(255),nullable=False)
    is_Completed:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    