from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, BusinessRule
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class RuleCreate(BaseModel):
    rule_name: str
    rule_type: str
    field: str
    condition: str
    threshold: Optional[float] = None
    action: str
    is_active: bool = True

class RuleResponse(RuleCreate):
    id: str
    created_at: datetime

router = APIRouter(tags=["business_rules"])

@router.get("/api/clients/{client_id}/rules", response_model=List[RuleResponse])
def list_rules(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(BusinessRule).filter(BusinessRule.client_id == client_id, BusinessRule.org_id == org_id).all()

@router.post("/api/clients/{client_id}/rules", response_model=RuleResponse)
def create_rule(client_id: str, rule: RuleCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_rule = BusinessRule(org_id=org_id, client_id=client_id, **rule.dict())
    db.add(db_rule)
    db.commit()
    db.refresh(db_rule)
    return db_rule

@router.put("/api/rules/{id}", response_model=RuleResponse)
def update_rule(id: str, rule: RuleCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_r = db.query(BusinessRule).filter(BusinessRule.id == id, BusinessRule.org_id == org_id).first()
    if not db_r:
        raise HTTPException(status_code=404, detail="Not found")
    
    for k, v in rule.dict().items():
        setattr(db_r, k, v)
        
    db.commit()
    db.refresh(db_r)
    return db_r

@router.delete("/api/rules/{id}")
def delete_rule(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_r = db.query(BusinessRule).filter(BusinessRule.id == id, BusinessRule.org_id == org_id).first()
    if not db_r:
        raise HTTPException(status_code=404, detail="Not found")
    
    db.delete(db_r)
    db.commit()
    return {"message": "Deleted"}
