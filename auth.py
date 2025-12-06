# auth.py
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from authlib.jose import jwt, JoseError

SECRET_KEY = "my_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict):
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = data.copy()
    payload.update({"exp": expire})

    header = {"alg": ALGORITHM}

    # authlib returns a string, so no .decode()
    token = jwt.encode(header, payload, SECRET_KEY)

    return token


def verify_token(token: str):
    try:
        claims = jwt.decode(token, SECRET_KEY)
        claims.validate()  # validates exp + format

        username = claims.get("sub")
        if username is None:
            raise HTTPException(401, "Invalid token")

        return username

    except JoseError:
        raise HTTPException(401, "Couldn't validate credentials")
