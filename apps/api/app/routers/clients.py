from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.client import Client
from app.models.user import User
from app.schemas.client import ClientUpdate, ClientResponse
from app.services.auth import get_current_user

router = APIRouter(prefix="/api/clients", tags=["clients"])


@router.get("", response_model=list[ClientResponse])
def list_clients(
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(Client)
    if status:
        q = q.filter(Client.status == status)
    clients = q.order_by(Client.created_at.desc()).all()
    return [_client_response(c) for c in clients]


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return _client_response(client)


@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: UUID,
    req: ClientUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    for key, value in req.model_dump(exclude_unset=True).items():
        setattr(client, key, value)
    db.commit()
    db.refresh(client)
    return _client_response(client)


def _client_response(client: Client) -> dict:
    return {
        "id": str(client.id),
        "lead_id": str(client.lead_id) if client.lead_id else None,
        "name": client.name,
        "email": client.email,
        "company": client.company,
        "package": client.package,
        "monthly_retainer": float(client.monthly_retainer),
        "status": client.status,
        "onboarded_at": str(client.onboarded_at) if client.onboarded_at else None,
        "created_at": str(client.created_at),
    }
