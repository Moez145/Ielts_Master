import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class evaluation_runs(Base):
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    attempt_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    evaluation_type:Mapped[str|None]=mapped_column(String(50),nullable=False)
    status:Mapped[str|None]=mapped_column(String(30),nullable=False)
    model_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    input_tokens:Mapped[int]=mapped_column(int,nullable=False)
    output_tokens:Mapped[int]=mapped_column(int,nullable=False)
    processing_time_ms:Mapped[int]=mapped_column(int,nullable=False)
    error_message:Mapped[str|None]=mapped_column(String(100),nullable=False)
    started_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    completed_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    