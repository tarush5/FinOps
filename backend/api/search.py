from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Client, Requirement, ExceptionModel

router = APIRouter(tags=["search"])

@router.get("/api/search")
def global_search(q: str = Query(...), org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    results = {"clients": [], "requirements": [], "exceptions": []}
    
    # Search clients
    clients = db.query(Client).filter(Client.org_id == org_id, Client.company_name.ilike(f"%{q}%")).all()
    results["clients"] = [{"id": c.id, "name": c.company_name, "type": "client"} for c in clients]
    
    # Search requirements
    reqs = db.query(Requirement).filter(Requirement.org_id == org_id, Requirement.title.ilike(f"%{q}%")).all()
    results["requirements"] = [{"id": r.id, "title": r.title, "code": r.code, "type": "requirement"} for r in reqs]
    
    # Search exceptions
    excs = db.query(ExceptionModel).filter(ExceptionModel.org_id == org_id, ExceptionModel.exception_code.ilike(f"%{q}%")).all()
    results["exceptions"] = [{"id": e.id, "code": e.exception_code, "type": "exception"} for e in excs]
    
    return results
