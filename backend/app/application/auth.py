import hashlib
import hmac
import time

from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert

from ..domain.errors import AppError
from ..infrastructure.models import LoginBucket, User
from ..infrastructure.security import dummy_hash, hasher, issue_token, verify_password


class AuthService:
    def __init__(self, session, settings):
        self.session, self.settings = session, settings

    def register(self, values):
        if self.session.scalar(select(User.id).where(User.email == str(values.email))):
            raise AppError(409, "email_conflict", "Não foi possível cadastrar este email.")
        user = User(name=values.name, email=str(values.email), password_hash=hasher.hash(values.password))
        self.session.add(user)
        self.session.commit()
        return user

    def _bucket(self, label, now):
        # Persist only HMAC identifiers, not email/IP in a security log table.
        key = hmac.new(self.settings.jwt_secret.get_secret_value().encode(), label.encode(), hashlib.sha256).hexdigest()
        insert = pg_insert if self.session.bind.dialect.name == "postgresql" else sqlite_insert
        self.session.execute(insert(LoginBucket).values(key=key, window_start=now, count=0).on_conflict_do_nothing())
        bucket = self.session.scalar(select(LoginBucket).where(LoginBucket.key == key).with_for_update())
        if now - bucket.window_start >= self.settings.login_window_seconds:
            bucket.window_start, bucket.count = now, 0
        return bucket

    def login(self, credentials, ip):
        now = int(time.time())
        # Always lock IP first, then its pair, to avoid cross-request lock inversion.
        ip_bucket = self._bucket("ip:" + ip, now)
        pair = self._bucket("pair:" + ip + ":" + str(credentials.email), now)
        if ip_bucket.count >= self.settings.login_ip_limit or pair.count >= self.settings.login_pair_limit:
            remaining = max(
                1, self.settings.login_window_seconds - (now - min(ip_bucket.window_start, pair.window_start))
            )
            self.session.commit()
            raise AppError(
                429,
                "rate_limited",
                "Muitas tentativas. Aguarde antes de tentar novamente.",
                {"Retry-After": str(remaining)},
            )
        ip_bucket.count += 1
        user = self.session.scalar(select(User).where(User.email == str(credentials.email)))
        correct = verify_password(credentials.password, user.password_hash if user else dummy_hash)
        if not user or not correct or not user.active:
            pair.count += 1
            self.session.commit()
            raise AppError(401, "invalid_credentials", "Email ou senha inválidos.", {"WWW-Authenticate": "Bearer"})
        if hasher.check_needs_rehash(user.password_hash):
            user.password_hash = hasher.hash(credentials.password)
        self.session.commit()
        return {
            "access_token": issue_token(user, self.settings),
            "expires_in": self.settings.token_minutes * 60,
            "user": user,
        }

    def logout(self, user):
        self.session.execute(update(User).where(User.id == user.id).values(token_version=User.token_version + 1))
        self.session.commit()
