from datetime import UTC, datetime, timedelta

import bcrypt
import jwt

from app.auth.exceptions import (
    ExpiredTokenException,
    InvalidTokenException,
    WrongTokenTypeException,
)
from app.core.config import settings

ACCESS_TOKEN = "access"
REFRESH_TOKEN = "refresh"



def _to_bytes(password: str) -> bytes:
    return password.encode("utf-8")[:72]


def hash_password(password: str) -> str:
    return bcrypt.hashpw(_to_bytes(password), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(_to_bytes(password), hashed.encode("utf-8"))
    except ValueError:
        return False



def create_token(user_id: int, token_type: str) -> str:
    now = datetime.now(UTC)
    if token_type == ACCESS_TOKEN:
        expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    else:
        expire = now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    payload = {
        "sub": str(user_id),
        "type": token_type,
        "iat": now,
        "exp": expire,
    }
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_token(token: str, expected_type: str) -> int:
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
            options={"require": ["exp", "sub", "type"]},
        )
    except jwt.ExpiredSignatureError:
        raise ExpiredTokenException()
    except jwt.InvalidTokenError:
        raise InvalidTokenException()

    if payload["type"] != expected_type:
        raise WrongTokenTypeException()

    try:
        return int(payload["sub"])
    except ValueError:
        raise InvalidTokenException()