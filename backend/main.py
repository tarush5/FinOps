from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database.connection import engine, Base
from backend.api import (
    auth, dashboard, clients, requirements, implementation, 
    data_sources, ingestion, mapping, business_rules, 
    reconciliation, exceptions, reports, uat, 
    production_readiness, audit, notifications, 
    search, analytics, automation, sql_studio, templates
)

from backend.database.init_db import seed

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FinOpsFlow v2 API")

@app.on_event("startup")
def on_startup():
    seed()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(clients.router)
app.include_router(requirements.router)
app.include_router(implementation.router)
app.include_router(data_sources.router)
app.include_router(ingestion.router)
app.include_router(mapping.router)
app.include_router(business_rules.router)
app.include_router(reconciliation.router)
app.include_router(exceptions.router)
app.include_router(reports.router)
app.include_router(uat.router)
app.include_router(production_readiness.router)
app.include_router(audit.router)
app.include_router(notifications.router)
app.include_router(search.router)
app.include_router(analytics.router)
app.include_router(automation.router)
app.include_router(sql_studio.router)
app.include_router(templates.router)

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/api/health")
def health():
    return {"status": "healthy", "service": "FinOpsFlow API", "version": "2.0.0"}
