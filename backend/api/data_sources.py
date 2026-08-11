from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Client, generate_uuid, DataSource
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import pandas as pd
import io

class DataSourceCreate(BaseModel):
    name: str
    source_type: str
    provider: str
    description: str
    frequency: str
    config: dict

class DataSourceResponse(DataSourceCreate):
    id: str
    status: str
    created_at: datetime

router = APIRouter(tags=["data_sources"])

@router.get("/api/clients/{client_id}/data-sources", response_model=List[DataSourceResponse])
def list_data_sources(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(DataSource).filter(DataSource.client_id == client_id, DataSource.org_id == org_id).all()

@router.post("/api/clients/{client_id}/data-sources", response_model=DataSourceResponse)
def create_data_source(client_id: str, ds: DataSourceCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_ds = DataSource(
        org_id=org_id,
        client_id=client_id,
        **ds.dict()
    )
    db.add(db_ds)
    db.commit()
    db.refresh(db_ds)
    return db_ds

@router.put("/api/data-sources/{id}", response_model=DataSourceResponse)
def update_data_source(id: str, ds: DataSourceCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_ds = db.query(DataSource).filter(DataSource.id == id, DataSource.org_id == org_id).first()
    if not db_ds:
        raise HTTPException(status_code=404, detail="Not found")
    
    for k, v in ds.dict().items():
        setattr(db_ds, k, v)
    
    db.commit()
    db.refresh(db_ds)
    return db_ds

@router.delete("/api/data-sources/{id}")
def delete_data_source(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    db_ds = db.query(DataSource).filter(DataSource.id == id, DataSource.org_id == org_id).first()
    if not db_ds:
        raise HTTPException(status_code=404, detail="Not found")
    
    db.delete(db_ds)
    db.commit()
    return {"message": "Deleted"}
