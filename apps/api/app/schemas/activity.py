from typing import Optional
from pydantic import BaseModel


class ActivityCreate(BaseModel):
    entity_type: str
    entity_id: str
    action: str
    details: Optional[str] = None


class ActivityResponse(BaseModel):
    id: str
    entity_type: str
    entity_id: str
    action: str
    details: Optional[str]
    created_at: str

    class Config:
        from_attributes = True
