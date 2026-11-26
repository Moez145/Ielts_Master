import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class feedback_items(Base):
    __tablename__ ="feedback_items"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    evaluation_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("evaluation_run_id.id"),default=uuid.uuid4)
    category:Mapped[str|None]=mapped_column(String(100),nullable=False)
    original_text:Mapped[str]=mapped_column(String(255),nullable=False)
    suggested_text:Mapped[str]=mapped_column(String(255),nullable=False)
    explanation:Mapped[str]=mapped_column(String(100),nullable=False)
    severity:Mapped[str]=mapped_column(String(30),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)