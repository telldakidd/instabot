from typing import Optional
from pydantic import BaseModel


class ClientCreate(BaseModel):
    name: str
    email: str
    company: Optional[str] = None
    package: str = "starter"
    monthly_retainer: float = 0


class ClientUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    package: Optional[str] = None
    monthly_retainer: Optional[float] = None
    status: Optional[str] = None


class ClientResponse(BaseModel):
    id: str
    lead_id: Optional[str]
    name: str
    email: str
    company: Optional[str]
    package: str
    monthly_retainer: float
    status: str
    onboarded_at: Optional[str]
    created_at: str

    class Config:
        from_attributes = True
