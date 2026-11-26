import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class notifications(Base):
    __tablename__ ="notifications"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=True)
    title:Mapped[str|None]=mapped_column(String(100),nullable=True)
    message:Mapped[str|None]=mapped_column(String(200),nullable=True)
    notification_Type:Mapped[str|None]=mapped_column(String(200),nullable=True)
    is_read:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)
    read_at:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    created_at:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    