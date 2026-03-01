from typing import Optional
from pydantic import BaseModel, EmailStr


class LeadCreate(BaseModel):
    name: str
    email: EmailStr
    company: Optional[str] = None
    source: str = "website"
    notes: Optional[str] = None
    tags: list[str] = []
    intake_answers: dict = {}


class LeadUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    company: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None
    tags: Optional[list[str]] = None
    intake_answers: Optional[dict] = None


class LeadResponse(BaseModel):
    id: str
    name: str
    email: str
    company: Optional[str]
    source: str
    status: str
    score: int
    notes: Optional[str]
    tags: list
    intake_answers: dict
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


class IntakeFormRequest(BaseModel):
    name: str
    email: EmailStr
    company: Optional[str] = None
    business_type: Optional[str] = None
    current_tools: Optional[str] = None
    pain_points: Optional[str] = None
    budget_range: Optional[str] = None
    timeline: Optional[str] = None
    how_found_us: Optional[str] = None
