from datetime import datetime
import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class notification_preferences(Base):
    __tablename__ = "notification_preferences"
    
    #primary_key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    email_enabled:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    push_enabled:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    study_reminders:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    marketing_emails:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    updated_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
    faqs:Mapped[str|None]=mapped_column(String(255),nullable=True)
    question:Mapped[str|None]=mapped_column(String(255),nullable=True)
    answer:Mapped[str|None]=mapped_column(String(255),nullable=True)
    category:Mapped[str|None]=mapped_column(String(100),nullable=True)
    display_order:Mapped[int|None]=mapped_column(nullable=True)
    is_published:Mapped[bool|None]=mapped_column(Boolean,default=True,nullable=False)
    created_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)