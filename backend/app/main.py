from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.staticfiles import StaticFiles

from .api.errors import install_handlers, unexpected_error_response
from .api.routes import router
from .config import Settings
from .infrastructure.database import database


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    engine, sessions = database(settings.database_url.get_secret_value())

    @asynccontextmanager
    async def lifespan(app):
        yield
        engine.dispose()

    app = FastAPI(
        title="FinTrack API",
        version="1.0.0",
        lifespan=lifespan,
        docs_url=None,
        redoc_url=None,
        description="Controle financeiro pessoal. Autenticação JWT e recursos privados por usuário. "
        "Dinheiro em strings decimais BRL; datas civis. Faça login e cole o token em Authorize. "
        "Consulte o BRD/ERS em docs/projeto-final para regras e limites.",
        openapi_tags=[
            {"name": tag}
            for tag in ["Autenticação", "Transações", "Metas", "Eventos", "Catálogos", "Indicadores", "Saúde"]
        ],
    )
    app.state.settings, app.state.engine, app.state.sessions = settings, engine, sessions
    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=False,
            allow_methods=["GET", "POST", "PATCH", "DELETE"],
            allow_headers=["Authorization", "Content-Type"],
        )

    @app.middleware("http")
    async def request_metadata(request, call_next):
        request.state.request_id = str(uuid4())
        try:
            response = await call_next(request)
        except Exception as exc:
            # Handle before ServerErrorMiddleware rethrows to the ASGI server's traceback logger.
            response = unexpected_error_response(request, exc)
        response.headers["X-Request-ID"] = request.state.request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Cache-Control"] = "no-store"
        return response

    install_handlers(app)
    app.include_router(router)
    app.mount("/docs-assets", StaticFiles(directory=Path(__file__).parent / "static"), name="docs-assets")

    @app.get("/docs", include_in_schema=False)
    def swagger():
        return get_swagger_ui_html(
            openapi_url="/openapi.json",
            title="FinTrack API — Swagger",
            swagger_js_url="/docs-assets/swagger-ui-bundle.js",
            swagger_css_url="/docs-assets/swagger-ui.css",
            swagger_favicon_url="/docs-assets/favicon-32x32.png",
        )

    return app
