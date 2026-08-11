from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, IndustryTemplate

router = APIRouter(tags=["templates"])

@router.get("/api/templates")
def list_templates(db: Session = Depends(get_db)):
    return db.query(IndustryTemplate).all()

@router.get("/api/templates/{industry}")
def get_template(industry: str, db: Session = Depends(get_db)):
    t = db.query(IndustryTemplate).filter(IndustryTemplate.industry == industry).first()
    if not t:
        raise HTTPException(status_code=404, detail="Template not found")
    return t

@router.post("/api/clients/{client_id}/apply-template")
def apply_template(client_id: str, industry: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    t = db.query(IndustryTemplate).filter(IndustryTemplate.industry == industry).first()
    if not t:
        raise HTTPException(status_code=404, detail="Template not found")
        
    # Mocking application logic
    return {"message": f"Applied {t.name} template to client {client_id}"}
