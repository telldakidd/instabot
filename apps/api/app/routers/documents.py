from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.document import Document
from app.models.lead import Lead
from app.models.client import Client
from app.models.project import Project
from app.models.user import User
from app.schemas.document import DocumentGenerateRequest, DocumentResponse
from app.services.auth import get_current_user
from app.services.document_generator import generate_document

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    doc_type: Optional[str] = Query(None),
    project_id: Optional[str] = Query(None),
    lead_id: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(Document)
    if doc_type:
        q = q.filter(Document.doc_type == doc_type)
    if project_id:
        q = q.filter(Document.project_id == project_id)
    if lead_id:
        q = q.filter(Document.lead_id == lead_id)
    docs = q.order_by(Document.created_at.desc()).all()
    return [_doc_response(d) for d in docs]


@router.get("/{doc_id}", response_model=DocumentResponse)
def get_document(
    doc_id: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return _doc_response(doc)


@router.post("/generate", response_model=DocumentResponse, status_code=201)
async def generate_doc(
    req: DocumentGenerateRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    # Build variables for template
    variables = dict(req.context)

    if req.lead_id:
        lead = db.query(Lead).filter(Lead.id == req.lead_id).first()
        if lead:
            variables.update({
                "client_name": lead.name,
                "client_company": lead.company or "",
                "notes": lead.notes or "",
                "pain_points": lead.intake_answers.get("pain_points", "") if lead.intake_answers else "",
            })

    if req.project_id:
        project = db.query(Project).filter(Project.id == req.project_id).first()
        if project:
            variables.update({
                "project_name": project.name,
                "description": project.description or "",
                "status": project.status,
                "package": project.package or "",
            })
            client = db.query(Client).filter(Client.id == project.client_id).first()
            if client:
                variables.update({
                    "client_name": client.name,
                    "client_company": client.company or "",
                    "package": client.package,
                    "setup_fee": str({"starter": 2500, "growth": 7500, "enterprise": 15000}.get(client.package, 0)),
                    "monthly_retainer": str(client.monthly_retainer),
                })

    content = await generate_document(req.doc_type, variables)

    doc = Document(
        project_id=req.project_id,
        lead_id=req.lead_id,
        doc_type=req.doc_type,
        title=f"{req.doc_type.replace('_', ' ').title()} — {variables.get('client_name', 'Draft')}",
        content=content,
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return _doc_response(doc)


def _doc_response(doc: Document) -> dict:
    return {
        "id": str(doc.id),
        "project_id": str(doc.project_id) if doc.project_id else None,
        "lead_id": str(doc.lead_id) if doc.lead_id else None,
        "doc_type": doc.doc_type,
        "title": doc.title,
        "content": doc.content,
        "created_at": str(doc.created_at),
    }
