import uuid
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy.sql import func
from sqlalchemy import Column,String,Boolean,DateTime,Float,Integer
from app.core.database import Base
from sqlalchemy import Float
from app.core.database import Base

class evaluation_usage(Base):
    __tablename__ ="evaluation_usage"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,nullable=False)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    evaluation_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    usage_Type:Mapped[str|None]=mapped_column(String(100),nullable=False)
    units_used:Mapped[Integer|None]=mapped_column(Integer,nullable=True)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)