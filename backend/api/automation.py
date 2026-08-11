from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from backend.database.models import generate_uuid, AutomationRun
from datetime import datetime
import time

router = APIRouter(tags=["automation"])

@router.post("/api/clients/{client_id}/automation/run")
def run_automation(client_id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    start = time.time()
    # Simulate processing
    time.sleep(1)
    duration = int(time.time() - start)
    
    run = AutomationRun(
        org_id=org_id,
        client_id=client_id,
        run_type="Full Pipeline",
        steps={"ingestion": "success", "validation": "success", "reconciliation": "success"},
        total_duration_seconds=duration,
        records_processed=1000,
        exceptions_found=15,
        status="COMPLETED"
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return {"message": "Pipeline completed", "run_id": run.id, "duration": duration}

@router.get("/api/automation/runs")
def list_runs(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(AutomationRun).filter(AutomationRun.org_id == org_id).order_by(AutomationRun.created_at.desc()).all()

@router.get("/api/automation/impact")
def get_impact(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return {
        "manual_hours": 120,
        "automated_hours": 2,
        "efficiency_gain": "98%"
    }
