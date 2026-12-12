class AppError(Exception):
    def __init__(self, status: int, code: str, message: str, headers: dict | None = None):
        self.status = status
        self.code = code
        self.message = message
        self.headers = headers
        super().__init__(message)


def unauthorized() -> AppError:
    return AppError(401, "unauthorized", "Autenticação inválida ou expirada.", {"WWW-Authenticate": "Bearer"})
