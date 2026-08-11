from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import Client, Transaction, ExceptionModel, AutomationRun

router = APIRouter(tags=["dashboard"])

@router.get("/api/dashboard")
@router.get("/api/dashboard/summary")
def get_summary(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    total_clients = db.query(Client).filter(Client.org_id == org_id).count()
    total_txns = db.query(Transaction).filter(Transaction.org_id == org_id).count()
    exceptions = db.query(ExceptionModel).filter(ExceptionModel.org_id == org_id).count()
    
    return {
        "total_clients": total_clients,
        "active_implementations": total_clients,
        "total_transactions": total_txns,
        "matched": total_txns - exceptions,
        "exceptions": exceptions,
        "match_rate": 90.0,
        "processing_time": 45,
        "automation_metrics": {"runs": 10, "saved_hours": 15}
    }

@router.get("/api/dashboard/reconciliation")
def get_reconciliation_trends(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return {"trends": [{"date": "2023-10-01", "matched": 1000, "mismatched": 20}]}

@router.get("/api/dashboard/exceptions")
def get_exception_trends(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return {"trends": [{"date": "2023-10-01", "critical": 5, "high": 10}]}

@router.get("/api/dashboard/charts")
def get_charts(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return {"charts": []}
