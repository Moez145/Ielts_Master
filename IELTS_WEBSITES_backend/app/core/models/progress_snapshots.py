import uuid
from datetime import datetime
from sqlalchemy import ForeignKey,Integer,Float
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy import Float
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class progress_snapshots(Base):
    __tablename__ = "progress_snapshots"
    
    # Primary Key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    snapshot_data:Mapped[dict|None]=mapped_column("snapshot_data",JSONB,nullable=True)
    listening_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    reading_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    writing_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    speaking_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    overall_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    