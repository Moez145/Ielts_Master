import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class course_modules(Base):
    __tablename__ ="course_modules"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    course_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)  
    title:Mapped[str]=mapped_column(String(255),nullable=False)
    description:Mapped[str]=mapped_column(String(255),nullable=False)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)