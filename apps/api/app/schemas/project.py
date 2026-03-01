from typing import Optional
from pydantic import BaseModel


class ProjectCreate(BaseModel):
    client_id: str
    name: str
    description: Optional[str] = None
    status: str = "backlog"
    package: Optional[str] = None


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    package: Optional[str] = None


class ProjectResponse(BaseModel):
    id: str
    client_id: str
    name: str
    description: Optional[str]
    status: str
    package: Optional[str]
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
