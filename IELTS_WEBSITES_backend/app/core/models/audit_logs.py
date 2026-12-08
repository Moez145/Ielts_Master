import uuid
from datetime import datetime
from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class audit_logs(Base):
    
    __tablename__ = "audit_logs"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )
    
    #action 
    action:Mapped[str|None]=mapped_column(
        String(100),
        nullable=True
    )
    
    #entity_type
    entity_type:Mapped[str|None]=mapped_column(
        String(100),
        nullable=True
    )
    
    #entity_id
    entity_id:Mapped[uuid.UUID|None]=mapped_column(
        UUID(as_uuid=True),
        nullable=True)
    
    #ip_address
    ip_address:Mapped[str|None]=mapped_column(
        String(100),
        nullable=True
    )
    
    #user_agent
    user_agent:Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )
    
    # Metadata
    metadata_audit: Mapped[dict | None] = mapped_column(
        "metadata",
        JSONB,
        nullable=True
    )

    # Creation Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
