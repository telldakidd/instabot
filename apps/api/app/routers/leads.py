from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.lead import Lead
from app.models.user import User
from app.schemas.lead import LeadCreate, LeadUpdate, LeadResponse
from app.services.auth import get_current_user
from app.services.scoring import compute_lead_score

router = APIRouter(prefix="/api/leads", tags=["leads"])


@router.get("", response_model=list[LeadResponse])
def list_leads(
    status: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(Lead)
    if status:
        q = q.filter(Lead.status == status)
    if source:
        q = q.filter(Lead.source == source)
    leads = q.order_by(Lead.created_at.desc()).all()
    return [_lead_response(l) for l in leads]


@router.post("", response_model=LeadResponse, status_code=201)
def create_lead(
    req: LeadCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    lead = Lead(**req.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return _lead_response(lead)


@router.get("/{lead_id}", response_model=LeadResponse)
def get_lead(
    lead_id: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return _lead_response(lead)


@router.put("/{lead_id}", response_model=LeadResponse)
def update_lead(
    lead_id: UUID,
    req: LeadUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    for key, value in req.model_dump(exclude_unset=True).items():
        setattr(lead, key, value)
    db.commit()
    db.refresh(lead)
    return _lead_response(lead)


@router.post("/{lead_id}/score", response_model=LeadResponse)
def score_lead(
    lead_id: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead.score = compute_lead_score(lead)
    db.commit()
    db.refresh(lead)
    return _lead_response(lead)


@router.post("/{lead_id}/convert")
def convert_lead(
    lead_id: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    from app.models.client import Client
    from app.models.project import Project

    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    if lead.status == "converted":
        raise HTTPException(status_code=400, detail="Lead already converted")

    # Create client
    package = "starter"
    retainers = {"starter": 500, "growth": 1500, "enterprise": 3500}
    client = Client(
        lead_id=lead.id,
        name=lead.name,
        email=lead.email,
        company=lead.company,
        package=package,
        monthly_retainer=retainers[package],
    )
    db.add(client)
    db.flush()

    # Create project
    project = Project(
        client_id=client.id,
        name=f"{lead.company or lead.name} — AI Implementation",
        description=f"AI automation project for {lead.company or lead.name}",
        package=package,
    )
    db.add(project)

    # Update lead status
    lead.status = "converted"
    db.commit()
    db.refresh(client)
    db.refresh(project)

    return {
        "message": "Lead converted successfully",
        "client_id": str(client.id),
        "project_id": str(project.id),
    }


def _lead_response(lead: Lead) -> dict:
    return {
        "id": str(lead.id),
        "name": lead.name,
        "email": lead.email,
        "company": lead.company,
        "source": lead.source,
        "status": lead.status,
        "score": lead.score,
        "notes": lead.notes,
        "tags": lead.tags or [],
        "intake_answers": lead.intake_answers or {},
        "created_at": str(lead.created_at),
        "updated_at": str(lead.updated_at),
    }
