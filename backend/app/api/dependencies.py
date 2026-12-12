from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from ..domain.errors import unauthorized
from ..infrastructure.models import User
from ..infrastructure.security import decode_token

bearer = HTTPBearer(auto_error=False, description="Cole o access_token retornado por POST /api/v1/auth/login.")


def session(request: Request):
    with request.app.state.sessions() as db:
        try:
            yield db
        except Exception:
            db.rollback()
            raise


def current_user(
    request: Request, credentials: HTTPAuthorizationCredentials | None = Depends(bearer), db=Depends(session)
):
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise unauthorized()
    identifier, version = decode_token(credentials.credentials, request.app.state.settings)
    user = db.get(User, identifier)
    if user is None or not user.active or user.token_version != version:
        raise unauthorized()
    return user
