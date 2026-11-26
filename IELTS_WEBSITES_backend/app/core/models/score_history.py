import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped,mapped_column

class score_history(Base):
    __tablename__ ="score_history"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=True)
    skill:Mapped[str|None]=mapped_column(String(150),nullable=True)
    band_score:Mapped[bool]=mapped_column(Boolean,default=2.0,nullable=False)
    source_type:Mapped[str|None]=mapped_column(String(200),nullable=True)
    source_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),default=uuid.uuid4)
    recorded_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    