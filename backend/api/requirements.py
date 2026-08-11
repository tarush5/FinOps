from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Requirement, Client
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class RequirementBase(BaseModel):
    title: str
    description: Optional[str] = ""
    business_objective: Optional[str] = "Automate operations"
    priority: Optional[str] = "HIGH"
    stakeholder: Optional[str] = "Client Lead"
    owner: Optional[str] = "Implementation Engineer"
    status: Optional[str] = "OPEN"
    acceptance_criteria: Optional[str] = "Standard validation pass"
    due_date: Optional[datetime] = None
    notes: Optional[str] = None

class RequirementCreate(RequirementBase):
    pass

class RequirementUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class RequirementResponse(RequirementBase):
    id: str
    code: str
    created_at: datetime
    updated_at: datetime

router = APIRouter(tags=["requirements"])

@router.get("/api/clients/{client_id}/requirements", response_model=List[RequirementResponse])
def list_requirements(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    # Verify client
    if not db.query(Client).filter(Client.id == client_id, Client.org_id == org_id).first():
        raise HTTPException(status_code=404, detail="Client not found")
    
    return db.query(Requirement).filter(Requirement.client_id == client_id, Requirement.org_id == org_id).all()

@router.post("/api/clients/{client_id}/requirements", response_model=RequirementResponse)
def create_requirement(client_id: str, req: RequirementCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    if not db.query(Client).filter(Client.id == client_id, Client.org_id == org_id).first():
        raise HTTPException(status_code=404, detail="Client not found")
    
    count = db.query(Requirement).filter(Requirement.client_id == client_id).count()
    code = f"REQ-{(count + 1):03d}"
    
    db_req = Requirement(
        org_id=org_id,
        client_id=client_id,
        code=code,
        **req.dict()
    )
    db.add(db_req)
    db.commit()
    db.refresh(db_req)
    return db_req

@router.get("/api/requirements/{id}", response_model=RequirementResponse)
def get_requirement(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    req = db.query(Requirement).filter(Requirement.id == id, Requirement.org_id == org_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Requirement not found")
    return req

@router.put("/api/requirements/{id}", response_model=RequirementResponse)
@router.put("/api/clients/{client_id}/requirements/{id}", response_model=RequirementResponse)
@router.put("/api/clients/{client_id}/requirements/{id}/status", response_model=RequirementResponse)
def update_requirement(id: str, req_in: RequirementUpdate, client_id: Optional[str] = None, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    req = db.query(Requirement).filter(Requirement.id == id, Requirement.org_id == org_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Requirement not found")
    
    for key, value in req_in.dict(exclude_unset=True).items():
        if value is not None:
            setattr(req, key, value)
    
    db.commit()
    db.refresh(req)
    return req

@router.delete("/api/requirements/{id}")
def delete_requirement(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    req = db.query(Requirement).filter(Requirement.id == id, Requirement.org_id == org_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Requirement not found")
    
    db.delete(req)
    db.commit()
    return {"message": "Deleted successfully"}
