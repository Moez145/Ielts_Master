import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer,Float
from sqlalchemy.dialects.postgresql import UUID,JSONB
from sqlalchemy.sql import func
from sqlalchemy import Float
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class plans(Base):
    __tablename__="plans"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    
    name:Mapped[str]=mapped_column(String(100),unique=True)
    description:Mapped[str]=mapped_column(String(255))
    price:Mapped[Float]=mapped_column(Float,nullable=False)
    currency:Mapped[str]=mapped_column(String(10))
    billing_interval:Mapped[str]=mapped_column(String(30))
    is_active:Mapped[Boolean]=mapped_column(Boolean,default=True)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)