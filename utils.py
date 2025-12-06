# utils.py
from passlib.context import CryptContext
from models import UserInDB

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# fake DB
fake_user_db = {
    "johndoe": {
        "username": "johndoe",
        "hashed_password": pwd_context.hash("secret123")
    }
}


def get_user(username: str):
    user = fake_user_db.get(username)
    if user:
        return UserInDB(**user)
    return None


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # bcrypt only supports up to 72 bytes → enforce safely
    if len(plain_password.encode("utf-8")) > 72:
        return False
    return pwd_context.verify(plain_password, hashed_password)
