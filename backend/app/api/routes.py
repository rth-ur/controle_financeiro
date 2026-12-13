from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Request, Response
from sqlalchemy import text

from .dependencies import current_user, session
from .schemas import (
    CatalogOut,
    ErrorResponse,
    EventCreate,
    EventOut,
    EventPatch,
    GoalCreate,
    GoalOut,
    GoalPatch,
    HealthOut,
    Login,
    Page,
    Register,
    SummaryOut,
    TokenOut,
    TransactionCreate,
    TransactionOut,
    TransactionPatch,
    UserOut,
)
from ..application.auth import AuthService
from ..application.finance import FinanceService, summary, validate_range
from ..domain.errors import AppError
from ..domain.rules import CATEGORIES, METHODS
from ..infrastructure.models import CalendarEvent, Goal, Transaction

ERROR_RESPONSES = {
    status: {"model": ErrorResponse, "description": description}
    for status, description in {
        401: "Autenticação ausente/inválida ou credenciais incorretas.",
        404: "Recurso inexistente ou pertencente a outro usuário.",
        409: "Conflito de integridade ou email duplicado.",
        422: "Entrada inválida. Nenhuma alteração aplicada.",
        429: "Limite de login excedido; veja Retry-After.",
        500: "Falha inesperada, sem detalhes internos.",
        503: "Persistência temporariamente indisponível.",
    }.items()
}
router = APIRouter(prefix="/api/v1", responses=ERROR_RESPONSES)


@router.post(
    "/auth/register",
    tags=["Autenticação"],
    response_model=UserOut,
    status_code=201,
    summary="Cadastrar usuário",
    description="Email normalizado e único; senha de 15–128 caracteres. Nenhum dado financeiro de exemplo é criado.",
)
def register(body: Register, request: Request, db=Depends(session)):
    return AuthService(db, request.app.state.settings).register(body)


@router.post(
    "/auth/login",
    tags=["Autenticação"],
    response_model=TokenOut,
    summary="Entrar",
    description="Retorna JWT de curta duração. Use o access_token em Authorize (Bearer). Senha incorreta e email ausente têm a mesma resposta.",
)
def login(body: Login, request: Request, db=Depends(session)):
    # Uvicorn does not trust arbitrary forwarded headers; nginx supplies the peer IP.
    return AuthService(db, request.app.state.settings).login(body, request.client.host if request.client else "unknown")


@router.get("/auth/me", tags=["Autenticação"], response_model=UserOut, summary="Consultar identidade autenticada")
def me(user=Depends(current_user)):
    return user


@router.post(
    "/auth/logout",
    tags=["Autenticação"],
    status_code=204,
    summary="Encerrar sessões",
    description="Invalida todos os JWTs anteriores deste usuário, inclusive em outras abas.",
)
def logout(request: Request, user=Depends(current_user), db=Depends(session)):
    AuthService(db, request.app.state.settings).logout(user)
    return Response(status_code=204)


def resource_routes(path, tag, model, create_schema, patch_schema, output_schema):
    """Share HTTP mechanics across the three identical owned-resource lifecycles."""
    resource = APIRouter(prefix=path, tags=[tag])

    @resource.post(
        "",
        response_model=output_schema,
        status_code=201,
        summary=f"Criar {tag.lower()}",
        description="Proprietário obtido do JWT. Valores monetários são strings decimais; frações de centavo são rejeitadas.",
    )
    def create(body: create_schema, user=Depends(current_user), db=Depends(session)):
        return FinanceService(db, model, user.id).create(body.model_dump())

    @resource.get(
        "",
        response_model=Page[output_schema],
        summary=f"Listar {tag.lower()}",
        description="Lista privada paginada. Data decrescente (metas: criação), ID ascendente no empate. "
        + {
            Goal: "Use apenas limit e offset. Filtros de data, tipo ou método retornam 422.",
            CalendarEvent: "Aceita datas inclusivas e tipo de evento. O filtro method retorna 422.",
            Transaction: "Aceita datas inclusivas, tipo (receita ou despesa) e método de pagamento.",
        }[model],
    )
    def listing(
        limit: int = Query(20, ge=1, le=100),
        offset: int = Query(0, ge=0),
        date_from: date | None = None,
        date_to: date | None = None,
        type: str | None = None,
        method: str | None = None,
        user=Depends(current_user),
        db=Depends(session),
    ):
        from ..domain.errors import AppError
        from ..domain.rules import EVENT_TYPES

        validate_range(date_from, date_to)
        filters = []
        if model is Goal and any(v is not None for v in (date_from, date_to, type, method)):
            raise AppError(422, "invalid_filter", "Metas não aceitam filtros de tipo, método ou data.")
        if model is CalendarEvent and method is not None:
            raise AppError(422, "invalid_filter", "Eventos não possuem método de pagamento.")
        if type is not None:
            if type not in (("receita", "despesa") if model is Transaction else EVENT_TYPES):
                raise AppError(422, "invalid_filter", "Tipo inválido.")
            filters.append(("type", "eq", type))
        if method is not None:
            if method not in METHODS:
                raise AppError(422, "invalid_filter", "Método inválido.")
            filters.append(("method", "eq", method))
        for field, operator, value in [("date", "ge", date_from), ("date", "le", date_to)]:
            if value is not None:
                filters.append((field, operator, value))
        return FinanceService(db, model, user.id).repository.page(limit, offset, filters)

    @resource.get("/{identifier}", response_model=output_schema, summary=f"Detalhar registro de {tag.lower()}")
    def detail(identifier: UUID, user=Depends(current_user), db=Depends(session)):
        return FinanceService(db, model, user.id).repository.get(identifier)

    @resource.patch(
        "/{identifier}",
        response_model=output_schema,
        summary=f"Atualizar registro de {tag.lower()}",
        description="Atualização parcial não vazia. ID, proprietário e timestamps são imutáveis. null somente em campos opcionais.",
    )
    def update(identifier: UUID, body: patch_schema, user=Depends(current_user), db=Depends(session)):
        return FinanceService(db, model, user.id).update(identifier, body.model_dump(exclude_unset=True))

    @resource.delete(
        "/{identifier}",
        status_code=204,
        summary=f"Excluir registro de {tag.lower()}",
        description="Exclusão definitiva apenas do registro indicado. Não exclui outras entidades. Repetir retorna 404.",
    )
    def delete(identifier: UUID, user=Depends(current_user), db=Depends(session)):
        FinanceService(db, model, user.id).delete(identifier)
        return Response(status_code=204)

    return resource


router.include_router(
    resource_routes("/transactions", "Transações", Transaction, TransactionCreate, TransactionPatch, TransactionOut)
)
router.include_router(resource_routes("/goals", "Metas", Goal, GoalCreate, GoalPatch, GoalOut))
router.include_router(resource_routes("/events", "Eventos", CalendarEvent, EventCreate, EventPatch, EventOut))


@router.get(
    "/catalogs",
    tags=["Catálogos"],
    response_model=CatalogOut,
    summary="Consultar categorias e métodos",
    description="Catálogo fixo RN13, somente leitura; categorias podem classificar receitas ou despesas.",
)
def catalogs(user=Depends(current_user)):
    return {"categories": CATEGORIES, "methods": METHODS}


@router.get(
    "/dashboard/summary",
    tags=["Indicadores"],
    response_model=SummaryOut,
    summary="Resumo mensal privado",
    description="Totais independentes de paginação, seis meses reais e distribuições. Poupança/variação sem base retorna null. Eventos e metas não alteram saldo.",
)
def dashboard(
    month: str | None = Query(None, description="YYYY-MM; padrão: mês atual em America/Sao_Paulo"),
    user=Depends(current_user),
    db=Depends(session),
):
    return summary(db, user.id, month)


@router.get("/health/live", tags=["Saúde"], response_model=HealthOut, summary="Verificar processo")
def live():
    return {"status": "ok"}


@router.get("/health/ready", tags=["Saúde"], response_model=HealthOut, summary="Verificar banco e schema")
def ready(db=Depends(session)):
    versions = set(db.execute(text("SELECT version_num FROM alembic_version")).scalars())
    if versions != {"0001"}:
        raise AppError(503, "schema_not_ready", "Migrações pendentes ou incompatíveis.")
    return {"status": "ready"}
