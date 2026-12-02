import uuid
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

#1. Schema for bookmarks
class BookmarksBaseModel(BaseModel):
    sample_answer_id: uuid.UUID | None = Field(default=None)
    lesson_id: uuid.UUID | None = Field(default=None)
    model_config = ConfigDict(from_attributes=True)
    
    
#2. Schema for creating bookmark
class BookmarkCreate(BookmarksBaseModel):
    pass

#3. Schema for bookmark response
class BookmarkResponse(BookmarksBaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime