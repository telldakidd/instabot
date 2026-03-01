from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.lead import Lead
from app.schemas.lead import IntakeFormRequest

router = APIRouter(prefix="/api/public", tags=["public"])


@router.post("/intake", status_code=201)
def public_intake(req: IntakeFormRequest, db: Session = Depends(get_db)):
    """Public endpoint — no auth required. Creates a lead from the intake form."""
    intake_answers = {}
    if req.business_type:
        intake_answers["business_type"] = req.business_type
    if req.current_tools:
        intake_answers["current_tools"] = req.current_tools
    if req.pain_points:
        intake_answers["pain_points"] = req.pain_points
    if req.budget_range:
        intake_answers["budget_range"] = req.budget_range
    if req.timeline:
        intake_answers["timeline"] = req.timeline
    if req.how_found_us:
        intake_answers["how_found_us"] = req.how_found_us

    lead = Lead(
        name=req.name,
        email=req.email,
        company=req.company,
        source="website",
        intake_answers=intake_answers,
    )
    db.add(lead)
    db.commit()
    db.refresh(lead)

    return {
        "message": "Thank you! We'll be in touch within 2 business days.",
        "lead_id": str(lead.id),
    }
