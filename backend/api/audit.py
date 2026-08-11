from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, AuditLog
from typing import List, Optional
from datetime import datetime

router = APIRouter(tags=["audit"])

@router.get("/api/audit-logs")
def get_audit_logs(
    entity_type: Optional[str] = None,
    action: Optional[str] = None,
    user_id: Optional[str] = None,
    org_id: str = Depends(get_current_org),
    db: Session = Depends(get_db)
):
    q = db.query(AuditLog).filter(AuditLog.org_id == org_id)
    if entity_type: q = q.filter(AuditLog.entity_type == entity_type)
    if action: q = q.filter(AuditLog.action == action)
    if user_id: q = q.filter(AuditLog.user_id == user_id)
    
    return q.order_by(AuditLog.created_at.desc()).limit(100).all()

def log_audit(db: Session, user_id: str, org_id: str, action: str, entity_type: str, entity_id: str, old_value=None, new_value=None, ip_address=None):
    log = AuditLog(
        org_id=org_id,
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        old_value=old_value,
        new_value=new_value,
        ip_address=ip_address
    )
    db.add(log)
    db.commit()
