from datetime import datetime, timedelta, timezone
from uuid import UUID

from argon2 import PasswordHasher, Type
from argon2.exceptions import VerificationError, InvalidHashError
import jwt

from ..domain.errors import unauthorized

hasher = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=1, type=Type.ID)
# Equalize the expensive password verification step for missing users.
dummy_hash = hasher.hash("not-a-user-password-used-for-timing-only")


def verify_password(password: str, encoded: str) -> bool:
    try:
        return hasher.verify(encoded, password)
    except (VerificationError, InvalidHashError):
        return False


def issue_token(user, settings):
    now = datetime.now(timezone.utc)
    return jwt.encode(
        {
            "sub": str(user.id),
            "ver": user.token_version,
            "iat": now,
            "exp": now + timedelta(minutes=settings.token_minutes),
            "iss": settings.jwt_issuer,
            "aud": settings.jwt_audience,
        },
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )


def decode_token(token, settings):
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret.get_secret_value(),
            algorithms=["HS256"],
            audience=settings.jwt_audience,
            issuer=settings.jwt_issuer,
            options={"require": ["sub", "ver", "iat", "exp", "iss", "aud"]},
        )
        identifier = UUID(payload["sub"])
        if type(payload["ver"]) is not int:
            raise ValueError("Invalid token version")
        return identifier, payload["ver"]
    except (jwt.InvalidTokenError, ValueError, KeyError, TypeError):
        raise unauthorized() from None
