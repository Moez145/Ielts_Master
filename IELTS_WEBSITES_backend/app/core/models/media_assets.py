import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer,Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy import Float
from sqlalchemy.orm import Mapped,mapped_column

class media_Assest(Base):
    __tablename__="media_Asset"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    file_name:Mapped[str]=mapped_column(String(255),nullable=False)
    storage_key:Mapped[str]=mapped_column(String(500),unique=True)
    file_type:Mapped[str]=mapped_column(String(50),nullable=False)
    mime_type:Mapped[str]=mapped_column(String(100),nullable=False)
    file_Size:Mapped[Integer]=mapped_column(Integer,nullable=False)
    duration_seconds:Mapped[Float]=mapped_column(Float,nullable=False)
    checksum:Mapped[str]=mapped_column(String(128),nullable=False)
    uploaded_By:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4,nullable=False)
    created_By:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    