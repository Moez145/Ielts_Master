import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Float
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class evaluation(Base):
    __tablename__ ="evaluation"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    evaluation_run_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("evaluation_run_id.id"),default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    task_Type:Mapped[str|None]=mapped_column(String(50),nullable=False)
    submitted_Text:Mapped[str|None]=mapped_column(String(50),nullable=False)
    audio_asset_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=True)
    transcript:Mapped[str|None]=mapped_column(String(255),nullable=False)
    task_response:Mapped[str|None]=mapped_column(String(255),nullable=False)
    overall_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    feedback_summary:Mapped[str|None]=mapped_column(String(255),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)