import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from pydantic import BaseModel
from sqlalchemy.orm import Mapped,mapped_column

class User(Base):
    __tablename__ = "users"
    
    #primary key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    
    #user details
    username:Mapped[str]=mapped_column(String(100),unique=True,nullable=False)
    email:Mapped[str]=mapped_column(String(100),unique=True,nullable=False,index=True)
    hashed_password:Mapped[str|None]=mapped_column(String(255),nullable=True)
    is_active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)
    is_verified:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)
    is_superuser:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)
    last_login_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
    
    
