# models.py
from pydantic import BaseModel

# Input model (for login)
class User(BaseModel):
    username: str
    password: str

# Database model (no plain password!)
class UserInDB(BaseModel):
    username: str
    hashed_password: str
