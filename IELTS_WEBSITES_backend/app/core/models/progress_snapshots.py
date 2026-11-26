import uuid
from datetime import datetime
from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class progress_snapshots(Base):
    __tablename__ = "progress_snapshots"
    
    # Primary Key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    snapshot_data:Mapped[dict|None]=mapped_column("snapshot_data",JSONB,nullable=True)
    listening_band:Mapped[float|None]=mapped_column(float,nullable=True)
    reading_band:Mapped[float|None]=mapped_column(float,nullable=True)
    writing_band:Mapped[float|None]=mapped_column(float,nullable=True)
    speaking_band:Mapped[float|None]=mapped_column(float,nullable=True)
    overall_band:Mapped[float|None]=mapped_column(float,nullable=True)
    