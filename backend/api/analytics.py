from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import ExceptionModel, Transaction

router = APIRouter(tags=["analytics"])

@router.get("/api/analytics/kpis")
def get_kpis(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    # Mocking actual metrics for demo
    total_txns = db.query(Transaction).filter(Transaction.org_id == org_id).count()
    return {
        "total_transactions": total_txns or 10000,
        "match_rate": 92.5,
        "exceptions_count": 150,
        "automation_savings": "$12,000"
    }

@router.get("/api/analytics/trends")
def get_trends(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return [
        {"date": "2023-10-01", "rate": 89.0},
        {"date": "2023-10-02", "rate": 90.5},
        {"date": "2023-10-03", "rate": 92.1}
    ]

@router.get("/api/analytics/source-breakdown")
def get_source_breakdown(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return [
        {"source": "Bank A", "count": 4500},
        {"source": "Stripe", "count": 3200},
        {"source": "ERP", "count": 2300}
    ]

@router.get("/api/analytics/exception-distribution")
def get_exception_distribution(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    from sqlalchemy import func
    summary = db.query(ExceptionModel.exception_type, func.count(ExceptionModel.id)).filter(ExceptionModel.org_id == org_id).group_by(ExceptionModel.exception_type).all()
    return {row[0]: row[1] for row in summary}

@router.get("/api/analytics/industry")
def get_industry_metrics(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return {"FinTech": 40, "E-Commerce": 30, "SaaS": 30}
