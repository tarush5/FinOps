from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, FieldMapping
from pydantic import BaseModel
from typing import List
from datetime import datetime
import difflib

class MappingCreate(BaseModel):
    data_source_id: str
    source_field: str
    target_field: str
    transformation_rule: str = None
    is_active: bool = True

class MappingResponse(MappingCreate):
    id: str
    created_at: datetime

router = APIRouter(tags=["mapping"])

@router.get("/api/clients/{client_id}/mappings", response_model=List[MappingResponse])
def list_mappings(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(FieldMapping).filter(FieldMapping.client_id == client_id, FieldMapping.org_id == org_id).all()

@router.post("/api/clients/{client_id}/mappings", response_model=List[MappingResponse])
def create_mappings(client_id: str, mappings: List[MappingCreate], org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    results = []
    for m in mappings:
        db_m = FieldMapping(org_id=org_id, client_id=client_id, **m.dict())
        db.add(db_m)
        results.append(db_m)
    db.commit()
    for r in results:
        db.refresh(r)
    return results

@router.put("/api/mappings/{id}", response_model=MappingResponse)
def update_mapping(id: str, mapping_in: MappingCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    m = db.query(FieldMapping).filter(FieldMapping.id == id, FieldMapping.org_id == org_id).first()
    if not m:
        raise HTTPException(status_code=404, detail="Not found")
    
    for k, v in mapping_in.dict().items():
        setattr(m, k, v)
    
    db.commit()
    db.refresh(m)
    return m

@router.delete("/api/mappings/{id}")
def delete_mapping(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    m = db.query(FieldMapping).filter(FieldMapping.id == id, FieldMapping.org_id == org_id).first()
    if not m:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(m)
    db.commit()
    return {"message": "Deleted"}

@router.get("/api/clients/{client_id}/mappings/suggest")
def suggest_mappings(client_id: str, columns: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    source_cols = columns.split(",")
    targets = ["amount", "transaction_date", "reference_id", "currency", "status"]
    suggestions = []
    
    for sc in source_cols:
        matches = difflib.get_close_matches(sc.lower(), targets, n=1, cutoff=0.6)
        if matches:
            suggestions.append({"source": sc, "target": matches[0]})
            
    return {"suggestions": suggestions}
