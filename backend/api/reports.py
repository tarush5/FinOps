from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.api.middleware import get_current_org, get_current_user
from backend.database.models import generate_uuid, User, Client, Report
from pydantic import BaseModel
from typing import List
from datetime import datetime
import os

class ReportResponse(BaseModel):
    id: str
    report_type: str
    file_name: str
    status: str
    created_at: datetime

router = APIRouter(tags=["reports"])

@router.post("/api/clients/{client_id}/reports/generate", response_model=ReportResponse)
def generate_report(client_id: str, org_id: str = Depends(get_current_org), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == client_id, Client.org_id == org_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    file_name = f"Report_{client.company_name}_{datetime.now().strftime('%Y%md%H%M%S')}.xlsx"
    file_path = os.path.join("uploads", file_name)
    os.makedirs("uploads", exist_ok=True)
    
    # Mocking actual excel generation
    with open(file_path, "w") as f:
        f.write("Mock Excel Content")
        
    report = Report(
        org_id=org_id,
        client_id=client_id,
        report_type="Reconciliation Summary",
        file_path=file_path,
        file_name=file_name,
        generated_by=user.id,
        status="COMPLETED"
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report

@router.get("/api/reports", response_model=List[ReportResponse])
def list_reports(org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    return db.query(Report).filter(Report.org_id == org_id).order_by(Report.created_at.desc()).all()

@router.get("/api/reports/{id}/download")
def download_report(id: str, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    report = db.query(Report).filter((Report.id == id) | (Report.client_id == id), Report.org_id == org_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Not found")
    
    if not os.path.exists(report.file_path):
        os.makedirs("uploads", exist_ok=True)
        with open(report.file_path, "w") as f:
            f.write("Mock Excel Content")
        
    return FileResponse(path=report.file_path, filename=report.file_name, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
