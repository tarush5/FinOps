from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Client, generate_uuid, ImplementationPhase
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class PhaseResponse(BaseModel):
    id: str
    phase_number: int
    phase_name: str
    description: str
    owner: str
    status: str
    completion_pct: float

class PhaseUpdate(BaseModel):
    status: str
    completion_pct: float
    notes: Optional[str] = None
    completed_date: Optional[datetime] = None

router = APIRouter(tags=["implementation"])

PHASES = [
    "Requirement Gathering", "Data Assessment", "Source System Analysis",
    "Schema Mapping", "Data Transformation", "Business Rule Configuration",
    "Reconciliation Setup", "Development", "UAT", "Production Readiness",
    "Go-Live", "Monitoring"
]

@router.get("/api/clients/{client_id}/implementation/phases", response_model=List[PhaseResponse])
def get_phases(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    phases = db.query(ImplementationPhase).join(Client).filter(ImplementationPhase.client_id == client_id, Client.org_id == org_id).order_by(ImplementationPhase.phase_number).all()
    return phases

@router.post("/api/clients/{client_id}/implementation/initialize")
def initialize_phases(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == client_id, Client.org_id == org_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    existing = db.query(ImplementationPhase).filter(ImplementationPhase.client_id == client_id).count()
    if existing > 0:
        raise HTTPException(status_code=400, detail="Phases already initialized")
    
    phases = []
    for i, name in enumerate(PHASES, 1):
        phase = ImplementationPhase(
            client_id=client_id,
            phase_number=i,
            phase_name=name,
            description=f"Phase {i}: {name}",
            owner=client.implementation_owner,
            status="NOT_STARTED"
        )
        db.add(phase)
        phases.append(phase)
    
    db.commit()
    return {"message": "Initialized 12 phases"}

@router.put("/api/clients/{client_id}/implementation/phases/{id}", response_model=PhaseResponse)
def update_phase(client_id: str, id: str, phase_in: PhaseUpdate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    phase = db.query(ImplementationPhase).join(Client).filter(ImplementationPhase.id == id, ImplementationPhase.client_id == client_id, Client.org_id == org_id).first()
    if not phase:
        raise HTTPException(status_code=404, detail="Phase not found")
    
    phase.status = phase_in.status
    phase.completion_pct = phase_in.completion_pct
    if phase_in.notes is not None:
        phase.notes = phase_in.notes
    if phase_in.completed_date is not None:
        phase.completed_date = phase_in.completed_date
        
    db.commit()
    db.refresh(phase)
    return phase

@router.get("/api/clients/{client_id}/implementation/progress")
def get_progress(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    phases = db.query(ImplementationPhase).join(Client).filter(ImplementationPhase.client_id == client_id, Client.org_id == org_id).all()
    if not phases:
        return {"overall_progress_pct": 0.0}
    
    total = sum(float(p.completion_pct or 0.0) for p in phases)
    avg = total / 12.0
    return {"overall_progress_pct": round(avg, 2)}
