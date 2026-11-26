import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class support_tickets(Base):
    __tablename__ = "support_tickets"
    
    #primary_key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    subject:Mapped[str|None]=mapped_column(String(255),nullable=False)
    description:Mapped[str|None]=mapped_column(String(255),nullable=False)
    status:Mapped[str|None]=mapped_column(String(100),nullable=False,default="open")
    priority:Mapped[str|None]=mapped_column(String(100),nullable=False,default="medium")
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
    
