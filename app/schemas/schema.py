from pydantic import BaseModel
from datetime import datetime

class TaskCreate(BaseModel):
    description: str
    scheduled_at: datetime

    priority: int = Field(default=5, ge=1, le=10)

    estimated_time: int  # minutes (e.g. 120)

class TaskResponse(BaseModel):
    id: int
    user_id: str

    description: str
    scheduled_at: datetime

    status: str
    priority: int
    estimated_time: int

    created_at: datetime

    class Config:
        from_attributes = True    
        
class TaskUpdate(BaseModel):
    description: str | None = None
    scheduled_at: datetime | None = None
    status: str | None = None
    priority: int | None = Field(default=None, ge=1, le=10)
    estimated_time: int | None = None        