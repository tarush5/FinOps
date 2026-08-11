from sqlalchemy.orm import Session
from backend.database.models import Organization, User, Client, generate_uuid
import bcrypt

def get_password_hash(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def seed_db(db: Session):
    # Setup single org
    org = Organization(name="FinOpsFlow Demo", slug="finopsflow-demo", industry="Finance")
    db.add(org)
    db.flush()

    # Users
    admin = User(org_id=org.id, email="admin@finopsflow.com", password_hash=get_password_hash("password123"), full_name="Admin User", role="ADMIN")
    engineer = User(org_id=org.id, email="engineer@finopsflow.com", password_hash=get_password_hash("password123"), full_name="Engineer User", role="IMPLEMENTATION_ENGINEER")
    db.add_all([admin, engineer])
    
    # Clients
    clients = [
        Client(org_id=org.id, company_name="ABC FinTech Corp", industry="FinTech"),
        Client(org_id=org.id, company_name="Nova E-Commerce Ltd", industry="E-Commerce"),
        Client(org_id=org.id, company_name="Metro Horizon Bank", industry="Banking"),
        Client(org_id=org.id, company_name="CloudScale SaaS Inc", industry="SaaS")
    ]
    db.add_all(clients)
    
    db.commit()
    print("Seeding complete.")

def seed():
    from backend.database.connection import engine, Base, SessionLocal
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Organization).count() == 0:
            seed_db(db)
    finally:
        db.close()

if __name__ == "__main__":
    seed()

