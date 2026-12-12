import logging
from uuid import uuid4

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, OperationalError, ProgrammingError
from starlette.exceptions import HTTPException

from ..domain.errors import AppError

logger = logging.getLogger("fintrack")


def unexpected_error_response(request, exc):
    # Never log exception repr or traceback: driver exceptions may contain bind values.
    logger.error(
        "unexpected_error type=%s request_id=%s", type(exc).__name__, getattr(request.state, "request_id", "-")
    )
    return error_response(request, 500, "internal_error", "Não foi possível concluir a operação.")


def error_response(request, status, code, message, details=None, headers=None):
    identifier = getattr(request.state, "request_id", str(uuid4()))
    return JSONResponse(
        status_code=status,
        headers=headers,
        content={
            "error": {"code": code, "message": message, "details": details or [], "request_id": identifier},
        },
    )


def install_handlers(app):
    @app.exception_handler(AppError)
    async def domain_error(request, exc):
        return error_response(request, exc.status, exc.code, exc.message, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        # Never serialize Pydantic's input/ctx: they can contain passwords or tokens.
        details = [{"field": ".".join(map(str, error["loc"])), "type": error["type"]} for error in exc.errors()]
        return error_response(
            request, 422, "validation_error", "Dados inválidos. Confira os campos informados.", details
        )

    @app.exception_handler(IntegrityError)
    async def integrity_error(request, exc):
        return error_response(request, 409, "integrity_conflict", "Operação em conflito com a integridade dos dados.")

    @app.exception_handler(OperationalError)
    @app.exception_handler(ProgrammingError)
    async def unavailable(request, exc):
        logger.error("database_unavailable request_id=%s", getattr(request.state, "request_id", "-"))
        return error_response(request, 503, "database_unavailable", "Persistência temporariamente indisponível.")

    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        return error_response(
            request,
            exc.status_code,
            "http_error",
            "Requisição não permitida ou recurso inexistente.",
            headers=exc.headers,
        )

    @app.exception_handler(Exception)
    async def unexpected(request, exc):
        return unexpected_error_response(request, exc)
