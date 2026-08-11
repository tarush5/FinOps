from sqlalchemy.orm import Session
from backend.database.models import AuditLog
import datetime

def create_audit_log(db: Session, user_id: str, org_id: str, action: str, entity_type: str, entity_id: str, old_value=None, new_value=None, ip_address=None):
    log = AuditLog(
        org_id=org_id,
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        old_value=old_value,
        new_value=new_value,
        ip_address=ip_address,
        created_at=datetime.datetime.utcnow()
    )
    db.add(log)
    db.commit()
