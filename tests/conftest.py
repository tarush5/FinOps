import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database.connection import get_db, engine, Base, SessionLocal
from sqlalchemy.orm import sessionmaker

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        from backend.database.models import User, Organization, Client, Transaction, ExceptionModel, Requirement, ImplementationPhase, DataSource, FieldMapping, BusinessRule, IngestionBatch, ReconciliationRun, ReconciliationResult, ExceptionComment, ValidationError, TransformationRule, UATTestCase, Report, AuditLog, Notification, IndustryTemplate, AutomationRun
        for model in [Transaction, ExceptionComment, ExceptionModel, ReconciliationResult, ReconciliationRun, IngestionBatch, FieldMapping, BusinessRule, DataSource, ImplementationPhase, UATTestCase, Requirement, Client, User, Organization, ValidationError, TransformationRule, Report, AuditLog, Notification, IndustryTemplate, AutomationRun]:
            try:
                db.query(model).delete()
            except Exception:
                pass
        db.commit()
    except Exception:
        db.rollback()
    finally:
        db.close()
    yield

@pytest.fixture
def db_session(setup_db):
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def test_client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    del app.dependency_overrides[get_db]

@pytest.fixture
def auth_headers(test_client):
    # register and login to get token
    test_client.post("/api/auth/register", json={
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
        "company_name": "Test Org"
    })
    response = test_client.post("/api/auth/login", json={
        "email": "test@example.com",
        "password": "password123"
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def seed_data(test_client, auth_headers):
    # Create client, transactions etc if needed
    pass
