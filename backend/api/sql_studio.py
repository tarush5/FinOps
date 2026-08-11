from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from backend.database.connection import get_db
from backend.api.middleware import get_current_org
from pydantic import BaseModel
import time

class SqlQuery(BaseModel):
    query: str

router = APIRouter(tags=["sql_studio"])

@router.post("/api/sql/execute")
def execute_sql(req: SqlQuery, org_id: str = Depends(get_current_org), db: Session = Depends(get_db)):
    # Extremely simplified and potentially unsafe for production,
    # but demonstrates the requirement. Real world needs strict RBAC.
    if not req.query.strip().lower().startswith("select"):
        raise HTTPException(status_code=400, detail="Only SELECT queries are allowed")
        
    start = time.time()
    try:
        result = db.execute(text(req.query)).fetchall()
        columns = result[0]._mapping.keys() if result else []
        rows = [dict(row._mapping) for row in result]
        duration = time.time() - start
        return {"columns": list(columns), "rows": rows, "duration_ms": int(duration * 1000)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/api/sql/queries")
def list_queries():
    return [
        {"name": "Transaction Volume by Source", "query": "SELECT source, count(*) FROM transactions GROUP BY source"},
        {"name": "Exceptions by Severity", "query": "SELECT severity, count(*) FROM exceptions GROUP BY severity"}
    ]
