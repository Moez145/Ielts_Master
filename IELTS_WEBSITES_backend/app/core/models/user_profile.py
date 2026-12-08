import uuid
from sqlalchemy import String,DateTime,Boolean,Column,ForeignKey,Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy import Float
from pydantic import BaseModel
from sqlalchemy.orm import Mapped,mapped_column


class User_Profile(Base):
    __tablename__ ="user_profiles"
    
    #primary_key
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(
    UUID(as_uuid=True),
    ForeignKey("users.id"),
    nullable=False
    )
    first_name:Mapped[String|None]=mapped_column(String(100),nullable=True)
    last_name:Mapped[String|None]=mapped_column(String(100),nullable=True)
    profile_picture_url:Mapped[String|None]=mapped_column(String(255),nullable=True)
    date_of_birth:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),nullable=False)
    country:Mapped[String|None]=mapped_column(String(100),nullable=True)
    native_language:Mapped[String|None]=mapped_column(String(100),nullable=True)
    target_band:Mapped[Float|None]=mapped_column(Float,nullable=True)
    target_exam_date:Mapped[DateTime|None]=mapped_column(DateTime(timezone=True),nullable=True)
    exam_type:Mapped[String|None]=mapped_column(String(50),nullable=True)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
    
    