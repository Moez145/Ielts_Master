import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Float,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy import Float
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class crition_score(Base):
    __tablename__ ="crition_score"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    evaluation_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("evaluation_run_id.id"),default=uuid.uuid4)
    crition_name:Mapped[str|None]=mapped_column(String(100),nullable=False)
    band_score:Mapped[Float]=mapped_column(Float,nullable=False)
    explanation:Mapped[str]=mapped_column(String(100),nullable=False)