import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class payment_webhook_events(Base):
    __tablename__ ="payment_webhook_events"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    provider:Mapped[str|None]=mapped_column(String(100),nullable=True)
    provider_event_id:Mapped[str|None]=mapped_column(String(255),unique=True,nullable=True)
    event_type:Mapped[str|None]=mapped_column(String(100),nullable=False)
    payload: Mapped[dict | None] = mapped_column("metadata",JSONB,nullable=True)
    processed_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)    
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)