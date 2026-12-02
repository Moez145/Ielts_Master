from pydantic import BaseModel, EmailStr, ConfigDict, Field
from datetime import datetime
from uuid import UUID
from typing import Any

# Create Schema
class AnswerEventCreate(BaseModel):
    attempt_answer_id:UUID
    previous_answer:dict[str,Any]|None=None
    new_answer:dict[str,Any]|None=None
    event_type:str
    
# Update Schema
class AnswerEventUpdate(BaseModel):
    previous_schema:dict[str,Any]|None=None
    new_answer:dict[str,Any]|None=None
    event_type:str
    
# Response Schema
class AnswerEventResponse(BaseModel):
    id:UUID
    attempt_answer_id:UUID
    previous_answer:dict[str,Any]|None=None
    new_answer:dict[str,Any]|None=None
    event_type:str
    created_at:datetime