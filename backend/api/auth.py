from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.database.connection import get_db
from backend.schemas.auth import UserRegister, UserLogin, TokenResponse, UserResponse
from backend.database.models import User, Organization, generate_uuid
import bcrypt
import jwt
from datetime import datetime, timedelta
from backend.config import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

@router.post("/register", response_model=TokenResponse)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    org_name = user_data.company_name or user_data.org_name or "Default Org"
    org_slug = f"{org_name.lower().replace(' ', '-')}-{generate_uuid()[:6]}"
    org = Organization(name=org_name, slug=org_slug, industry=user_data.industry or "Fintech")
    db.add(org)
    db.flush()

    user = User(
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        full_name=user_data.full_name,
        org_id=org.id,
        role="ADMIN"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.refresh(org)

    access_token = create_access_token(data={"sub": user.id})
    user_resp = UserResponse(id=user.id, email=user.email, full_name=user.full_name, role=user.role, org_id=user.org_id, org_name=org.name)
    return TokenResponse(access_token=access_token, user=user_resp)

@router.post("/login", response_model=TokenResponse)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    org = db.query(Organization).filter(Organization.id == user.org_id).first()
    access_token = create_access_token(data={"sub": user.id})
    user_resp = UserResponse(id=user.id, email=user.email, full_name=user.full_name, role=user.role, org_id=user.org_id, org_name=org.name if org else None)
    return TokenResponse(access_token=access_token, user=user_resp)

from backend.api.middleware import get_current_user

@router.get("/me", response_model=UserResponse)
def get_me(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    org = db.query(Organization).filter(Organization.id == user.org_id).first()
    return UserResponse(id=user.id, email=user.email, full_name=user.full_name, role=user.role, org_id=user.org_id, org_name=org.name if org else None)

