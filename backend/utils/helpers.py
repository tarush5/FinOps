import bcrypt
from datetime import datetime

def format_inr(amount: float) -> str:
    return f"₹ {amount:,.2f}"

def parse_currency(amount_str: str) -> float:
    try:
        clean_str = amount_str.replace('₹', '').replace(',', '').strip()
        return float(clean_str)
    except:
        return 0.0

def normalize_date(date_str: str) -> datetime:
    return datetime.strptime(date_str, "%Y-%m-%d")

def generate_code(prefix: str, db, model) -> str:
    count = db.query(model).count()
    return f"{prefix}-{(count + 1):04d}"

def calculate_match_rate(matched: int, total: int) -> float:
    if total == 0:
        return 0.0
    return round((matched / total) * 100, 2)

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
