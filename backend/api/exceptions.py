from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org, get_current_user
from backend.database.models import ExceptionModel, generate_uuid, User, ExceptionComment
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ResolveRequest(BaseModel):
    notes: str

class CommentRequest(BaseModel):
    comment: str

class ExceptionResponse(BaseModel):
    id: str
    exception_code: str
    reference_id: str
    exception_type: str
    expected_amount: float
    actual_amount: float
    difference: float
    severity: str
    status: str
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None
    created_at: datetime
    resolved_at: Optional[datetime] = None

router = APIRouter(tags=["exceptions"])

@router.get("/api/exceptions", response_model=List[ExceptionResponse])
@router.get("/api/exceptions/{client_id}", response_model=List[ExceptionResponse])
@router.get("/api/clients/{client_id}/exceptions", response_model=List[ExceptionResponse])
def list_exceptions(client_id: Optional[str] = None, type: Optional[str] = None, severity: Optional[str] = None, status: Optional[str] = None, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    q = db.query(ExceptionModel).filter(ExceptionModel.org_id == org_id)
    if client_id:
        # Check if client_id is actually an exception id
        exc_check = db.query(ExceptionModel).filter(ExceptionModel.id == client_id, ExceptionModel.org_id == org_id).first()
        if exc_check:
            return [exc_check]
        q = q.filter(ExceptionModel.client_id == client_id)
    if type: q = q.filter(ExceptionModel.exception_type == type)
    if severity: q = q.filter(ExceptionModel.severity == severity)
    if status: q = q.filter(ExceptionModel.status == status)
    return q.all()

@router.get("/api/exceptions/{id}")
def get_exception(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    exc = db.query(ExceptionModel).filter(ExceptionModel.id == id, ExceptionModel.org_id == org_id).first()
    if not exc:
        raise HTTPException(status_code=404, detail="Not found")
    
    comments = db.query(ExceptionComment).filter(ExceptionComment.exception_id == id).all()
    
    return {
        "exception": exc,
        "comments": [{"user_id": c.user_id, "comment": c.comment, "created_at": c.created_at} for c in comments]
    }

@router.put("/api/exceptions/{id}")
def update_exception(id: str, status: str = None, assigned_to: str = None, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    exc = db.query(ExceptionModel).filter(ExceptionModel.id == id, ExceptionModel.org_id == org_id).first()
    if not exc:
        raise HTTPException(status_code=404, detail="Not found")
    
    if status: exc.status = status
    if assigned_to: exc.assigned_to = assigned_to
    db.commit()
    return {"message": "Updated"}

@router.post("/api/exceptions/{id}/resolve")
def resolve_exception(id: str, req: ResolveRequest, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    exc = db.query(ExceptionModel).filter(ExceptionModel.id == id, ExceptionModel.org_id == org_id).first()
    if not exc:
        raise HTTPException(status_code=404, detail="Not found")
    
    exc.status = "Resolved"
    exc.resolution_notes = req.notes
    exc.resolved_at = datetime.utcnow()
    db.commit()
    return {"message": "Resolved"}

@router.post("/api/exceptions/{id}/escalate")
def escalate_exception(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    exc = db.query(ExceptionModel).filter(ExceptionModel.id == id, ExceptionModel.org_id == org_id).first()
    if not exc:
        raise HTTPException(status_code=404, detail="Not found")
    
    exc.status = "Escalated"
    exc.severity = "Critical"
    db.commit()
    return {"message": "Escalated"}

@router.post("/api/exceptions/{id}/comments")
def add_comment(id: str, req: CommentRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    exc = db.query(ExceptionModel).filter(ExceptionModel.id == id, ExceptionModel.org_id == user.org_id).first()
    if not exc:
        raise HTTPException(status_code=404, detail="Not found")
    
    comment = ExceptionComment(exception_id=id, user_id=user.id, comment=req.comment)
    db.add(comment)
    db.commit()
    return {"message": "Comment added"}

@router.get("/api/exceptions/summary")
def get_summary(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    from sqlalchemy import func
    summary = db.query(ExceptionModel.severity, func.count(ExceptionModel.id)).filter(ExceptionModel.org_id == org_id).group_by(ExceptionModel.severity).all()
    return {"summary": {row[0]: row[1] for row in summary}}
