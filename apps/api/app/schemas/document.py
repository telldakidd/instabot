from typing import Optional
from pydantic import BaseModel


class DocumentGenerateRequest(BaseModel):
    doc_type: str  # proposal, sow, contract, recap, status_update
    lead_id: Optional[str] = None
    project_id: Optional[str] = None
    context: dict = {}  # additional context for generation


class DocumentResponse(BaseModel):
    id: str
    project_id: Optional[str]
    lead_id: Optional[str]
    doc_type: str
    title: str
    content: str
    created_at: str

    class Config:
        from_attributes = True
