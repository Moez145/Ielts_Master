import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class vocabulary_reviews(Base):
    __tablename__ ="vocabulary_reviews"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),primary_key=True,default=uuid.uuid4,nullable=False)
    vocabulary_item_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),primary_key=True,nullable=False)
    familiarity_level:Mapped[int]=mapped_column(Integer,nullable=False)
    next_review_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    last_review_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    