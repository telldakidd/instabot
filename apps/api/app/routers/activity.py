from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.activity import ActivityLog
from app.models.user import User
from app.schemas.activity import ActivityCreate, ActivityResponse
from app.services.auth import get_current_user

router = APIRouter(prefix="/api/activity", tags=["activity"])


@router.get("", response_model=list[ActivityResponse])
def list_activity(
    entity_type: Optional[str] = Query(None),
    entity_id: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(ActivityLog)
    if entity_type:
        q = q.filter(ActivityLog.entity_type == entity_type)
    if entity_id:
        q = q.filter(ActivityLog.entity_id == entity_id)
    entries = q.order_by(ActivityLog.created_at.desc()).limit(100).all()
    return [_activity_response(a) for a in entries]


@router.post("", response_model=ActivityResponse, status_code=201)
def log_activity(
    req: ActivityCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    entry = ActivityLog(**req.model_dump())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return _activity_response(entry)


def _activity_response(entry: ActivityLog) -> dict:
    return {
        "id": str(entry.id),
        "entity_type": entry.entity_type,
        "entity_id": str(entry.entity_id),
        "action": entry.action,
        "details": entry.details,
        "created_at": str(entry.created_at),
    }
