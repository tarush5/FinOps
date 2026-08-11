from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Client
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ClientCreate(BaseModel):
    company_name: Optional[str] = None
    name: Optional[str] = None
    industry: Optional[str] = "FinTech"
    contact_person: Optional[str] = "Admin"
    contact_email: Optional[str] = "admin@client.com"
    contact_phone: Optional[str] = "555-0199"
    implementation_owner: Optional[str] = "Engineer"

class ClientResponse(BaseModel):
    id: str
    company_name: str
    name: Optional[str] = None
    industry: str
    status: str
    go_live_date: Optional[datetime] = None

router = APIRouter(prefix="/api/clients", tags=["clients"])

@router.get("", response_model=List[ClientResponse])
@router.get("/", response_model=List[ClientResponse])
def list_clients(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    clients = db.query(Client).filter(Client.org_id == org_id).all()
    for c in clients:
        c.name = c.company_name
    return clients

@router.post("", response_model=ClientResponse)
@router.post("/", response_model=ClientResponse)
def create_client(client_in: ClientCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    cname = client_in.company_name or client_in.name or "Untitled Client"
    client = Client(
        org_id=org_id,
        company_name=cname,
        industry=client_in.industry or "FinTech",
        contact_person=client_in.contact_person or "Admin",
        contact_email=client_in.contact_email or "admin@client.com",
        contact_phone=client_in.contact_phone or "555-0199",
        implementation_owner=client_in.implementation_owner or "Engineer"
    )
    db.add(client)
    db.commit()
    db.refresh(client)
    client.name = client.company_name
    return client

@router.get("/{id}")
def get_client(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == id, Client.org_id == org_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    return {
        "id": client.id,
        "company_name": client.company_name,
        "name": client.company_name,
        "industry": client.industry,
        "status": client.status,
        "stats": {
            "txn_count": 0,
            "match_rate": 0.0,
            "exception_count": 0,
            "implementation_progress": 0
        }
    }

@router.put("/{id}")
def update_client(id: str, client_in: ClientCreate, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == id, Client.org_id == org_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    cname = client_in.company_name or client_in.name
    if cname:
        client.company_name = cname
    if client_in.industry:
        client.industry = client_in.industry
    
    db.commit()
    db.refresh(client)
    client.name = client.company_name
    return client

@router.delete("/{id}")
def delete_client(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == id, Client.org_id == org_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    db.delete(client)
    db.commit()
    return {"message": "Client deleted successfully"}

