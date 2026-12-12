from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)
    database_url: SecretStr
    jwt_secret: SecretStr
    jwt_issuer: str = "fintrack"
    jwt_audience: str = "fintrack-web"
    token_minutes: int = Field(default=15, ge=1, le=60)
    cors_origins: list[str] = []
    login_window_seconds: int = Field(default=900, ge=60)
    login_pair_limit: int = Field(default=5, ge=1)
    login_ip_limit: int = Field(default=50, ge=1)

    @field_validator("jwt_secret")
    @classmethod
    def strong_secret(cls, value: SecretStr) -> SecretStr:
        raw = value.get_secret_value()
        if len(raw) < 32 or "change" in raw.lower() or "replace" in raw.lower():
            raise ValueError("JWT_SECRET deve ser aleatório, com pelo menos 32 caracteres.")
        return value

    @field_validator("cors_origins")
    @classmethod
    def explicit_origins(cls, origins: list[str]) -> list[str]:
        if any("*" in origin or not origin.startswith(("http://", "https://")) for origin in origins):
            raise ValueError("CORS exige origens HTTP explícitas, sem wildcard.")
        return origins
