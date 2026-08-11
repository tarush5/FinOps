from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.database.connection import get_db
from backend.database import models

router = APIRouter()

@router.get("")
def list_tenants(db: Session = Depends(get_db)):
    tenants = db.query(models.Tenant).all()
    result = []
    for t in tenants:
        tx_count = db.query(func.count(models.Transaction.id)).filter(models.Transaction.tenant_id == t.id).scalar()
        result.append({"id": t.id, "name": t.name, "code": t.code, "industry": t.industry, "status": t.status, "transaction_count": tx_count})
    return result

@router.get("/{tenant_id}")
def get_tenant(tenant_id: int, db: Session = Depends(get_db)):
    tenant = db.query(models.Tenant).filter(models.Tenant.id == tenant_id).first()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return tenant

@router.get("/{tenant_id}/summary")
def get_tenant_summary(tenant_id: int, db: Session = Depends(get_db)):
    total_txns = db.query(func.count(models.Transaction.id)).filter(models.Transaction.tenant_id == tenant_id).scalar()
    sources_count = db.query(func.count(models.DataSource.id)).filter(models.DataSource.tenant_id == tenant_id).scalar()
    exceptions = db.query(func.count(models.Exception.id)).filter(models.Exception.tenant_id == tenant_id, models.Exception.status == "Open").scalar()
    
    last_run = db.query(models.ReconciliationRun).filter(models.ReconciliationRun.tenant_id == tenant_id).order_by(models.ReconciliationRun.id.desc()).first()
    match_rate = last_run.match_rate if last_run else 0.0
    matched = last_run.matched if last_run else 0
    
    return {
        "total_transactions": total_txns,
        "matched_transactions": matched,
        "open_exceptions": exceptions,
        "match_rate": match_rate,
        "sources_count": sources_count
    }
