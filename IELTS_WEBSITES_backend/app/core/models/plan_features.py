import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class plan_features(Base):
    __tablename__="plan_features"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    plan_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),unique=True,default=uuid.uuid4,nullable=True)
    feature_key:Mapped[str]=mapped_column(String(100),unique=True)
    feature_name:Mapped[str]=mapped_column(String(255))
    feature_limit:Mapped[int]=mapped_column(Integer)
    is_enabled:Mapped[bool]=mapped_column(Boolean,default=True)