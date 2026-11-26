import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class knowledge_documents(Base):
    __tablename__="knowledge_documents"
    
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    title:Mapped[str]=mapped_column(String(255),nullable=False)
    source_Type:Mapped[str]=mapped_column(String(50),nullable=False)
    source_url:Mapped[str]=mapped_column(String(30),nullable=False)
    storage_key:Mapped[str]=mapped_column(String(500),nullable=False)
    document_status:Mapped[str]=mapped_column(String(30),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)    