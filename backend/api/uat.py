from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, UATTestCase
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class UATCreate(BaseModel):
    requirement_id: str
    scenario: str
    input_description: str
    expected_result: str
    tester: str

class UATUpdate(BaseModel):
    status: str
    actual_result: str
    notes: Optional[str] = None

class UATResponse(BaseModel):
    id: str
    test_code: str
    scenario: str
    status: str
    created_at: datetime

router = APIRouter(tags=["uat"])

@router.get("/api/clients/{client_id}/uat", response_model=List[UATResponse])
def list_uat(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(UATTestCase).filter(UATTestCase.client_id == client_id, UATTestCase.org_id == org_id).all()

@router.post("/api/clients/{client_id}/uat", response_model=UATResponse)
def create_uat(client_id: str, req: UATCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    count = db.query(UATTestCase).filter(UATTestCase.client_id == client_id).count()
    test_code = f"TC-{(count + 1):03d}"
    
    uat = UATTestCase(org_id=org_id, client_id=client_id, test_code=test_code, **req.dict())
    db.add(uat)
    db.commit()
    db.refresh(uat)
    return uat

@router.put("/api/uat/{id}")
def update_uat(id: str, req: UATUpdate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    uat = db.query(UATTestCase).filter(UATTestCase.id == id, UATTestCase.org_id == org_id).first()
    if not uat:
        raise HTTPException(status_code=404, detail="Not found")
    
    uat.status = req.status
    uat.actual_result = req.actual_result
    uat.notes = req.notes
    uat.tested_date = datetime.utcnow()
    
    db.commit()
    return {"message": "Updated"}

@router.get("/api/clients/{client_id}/uat/summary")
def get_uat_summary(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    cases = db.query(UATTestCase).filter(UATTestCase.client_id == client_id, UATTestCase.org_id == org_id).all()
    total = len(cases)
    if total == 0:
        return {"completion_pct": 0, "passed": 0, "failed": 0, "blocked": 0, "not_tested": 0}
        
    passed = sum(1 for c in cases if c.status == "PASSED")
    failed = sum(1 for c in cases if c.status == "FAILED")
    blocked = sum(1 for c in cases if c.status == "BLOCKED")
    not_tested = sum(1 for c in cases if c.status == "NOT_TESTED")
    
    completion = ((passed + failed) / total) * 100
    
    return {
        "completion_pct": round(completion, 2),
        "passed": passed,
        "failed": failed,
        "blocked": blocked,
        "not_tested": not_tested
    }
