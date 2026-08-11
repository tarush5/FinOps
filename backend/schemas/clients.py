from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ClientBase(BaseModel):
    company_name: str
    industry: str
    contact_person: str
    contact_email: str
    contact_phone: str
    implementation_owner: str

class ClientCreate(ClientBase):
    pass

class ClientUpdate(ClientBase):
    status: str
    go_live_date: Optional[datetime] = None

class ClientResponse(ClientBase):
    id: str
    org_id: str
    status: str
    go_live_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

class ClientListResponse(BaseModel):
    items: List[ClientResponse]
    total: int

class ClientDetailResponse(ClientResponse):
    stats: dict
