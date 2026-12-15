from datetime import date, datetime
from decimal import Decimal
import re
from typing import Annotated, Generic, Literal, TypeVar
from uuid import UUID

from pydantic import (
    BaseModel,
    BeforeValidator,
    ConfigDict,
    EmailStr,
    Field,
    PlainSerializer,
    StringConstraints,
    computed_field,
    field_validator,
    model_validator,
)

from ..domain.rules import CATEGORIES, METHODS, money, percent

Money = Annotated[
    Decimal,
    BeforeValidator(money, json_schema_input_type=str),
    PlainSerializer(lambda v: f"{v:.2f}", return_type=str),
]
PositiveMoney = Annotated[Money, Field(gt=0)]
Text100 = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
Description = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=150)]
Kind = Literal["receita", "despesa"]
EventKind = Literal["salario", "extra", "fixo", "recorrente", "vencimento", "outro"]


def civil_date(value):
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Informe uma data YYYY-MM-DD.")
    return date.fromisoformat(value)


CivilDate = Annotated[date, BeforeValidator(civil_date)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Login(Input):
    email: EmailStr = Field(max_length=254, examples=["pessoa@example.com"])
    password: str = Field(min_length=1, max_length=128, repr=False)

    @field_validator("email", mode="before")
    @classmethod
    def normalized_email(cls, value):
        return value.strip().lower() if isinstance(value, str) else value


class Register(Login):
    name: Text100
    password: str = Field(min_length=15, max_length=128, repr=False)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    email: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserOut


class TransactionCreate(Input):
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "description": "Mercado",
                    "value": "125.50",
                    "type": "despesa",
                    "method": "pix",
                    "category": "alimentação",
                    "date": "2026-12-12",
                }
            ]
        }
    )
    description: Description = Field(examples=["Compra do mês"])
    value: PositiveMoney = Field(examples=["125.50"])
    type: Kind
    method: str
    category: str
    date: CivilDate

    @field_validator("method", "category")
    @classmethod
    def catalog(cls, value, info):
        if value not in (METHODS if info.field_name == "method" else CATEGORIES):
            raise ValueError("Código não pertence ao catálogo.")
        return value


class GoalCreate(Input):
    model_config = ConfigDict(
        json_schema_extra={"examples": [{"name": "Reserva", "target": "5000.00", "current": "250.00"}]}
    )
    name: Text100
    target: PositiveMoney = Field(examples=["5000.00"])
    current: Money = Decimal("0.00")
    emoji: str | None = Field(default=None, max_length=32)


class EventCreate(Input):
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [{"title": "Conta de energia", "type": "vencimento", "date": "2026-12-20", "value": "80.00"}]
        }
    )
    title: Title
    type: EventKind
    date: CivilDate
    value: Money | None = None
    notes: str | None = Field(default=None, max_length=1000)


class Patch(Input):
    @model_validator(mode="after")
    def supplied_fields(self):
        if not self.model_fields_set:
            raise ValueError("Informe ao menos um campo para atualizar.")
        nullable = {"emoji", "notes"}
        if isinstance(self, EventPatch):
            nullable.add("value")
        if any(getattr(self, key) is None and key not in nullable for key in self.model_fields_set):
            raise ValueError("Campo obrigatório não aceita null.")
        return self


class TransactionPatch(Patch):
    description: Description | None = None
    value: PositiveMoney | None = None
    type: Kind | None = None
    method: str | None = None
    category: str | None = None
    date: CivilDate | None = None
    catalog = field_validator("method", "category")(TransactionCreate.catalog.__func__)


class GoalPatch(Patch):
    name: Text100 | None = None
    target: PositiveMoney | None = None
    current: Money | None = None
    emoji: str | None = Field(default=None, max_length=32)


class EventPatch(Patch):
    title: Title | None = None
    type: EventKind | None = None
    date: CivilDate | None = None
    value: Money | None = None
    notes: str | None = Field(default=None, max_length=1000)


class RecordOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    created_at: datetime
    updated_at: datetime


DecimalOut = Annotated[Decimal, PlainSerializer(lambda v: f"{v:.2f}", return_type=str)]


class TransactionOut(RecordOut):
    description: str
    value: DecimalOut
    type: Kind
    method: str
    category: str
    date: date


class GoalOut(RecordOut):
    name: str
    target: DecimalOut
    current: DecimalOut
    emoji: str | None

    @computed_field
    @property
    def progress(self) -> Decimal:
        return percent(self.current, self.target)

    @computed_field
    @property
    def remaining(self) -> DecimalOut:
        return max(self.target - self.current, Decimal("0"))

    @computed_field
    @property
    def completed(self) -> bool:
        return self.current >= self.target


class EventOut(RecordOut):
    title: str
    type: EventKind
    date: date
    value: DecimalOut | None
    notes: str | None


T = TypeVar("T")


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    limit: int
    offset: int


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: list[dict] = []
    request_id: str


class ErrorResponse(BaseModel):
    error: ErrorDetail


class TotalsOut(BaseModel):
    income: DecimalOut
    expenses: DecimalOut
    balance: DecimalOut


class MonthOut(TotalsOut):
    month: str


class SummaryOut(TotalsOut):
    month: str
    date_from: date
    date_to: date
    savings_rate: Decimal | None
    balance_change: DecimalOut
    income_change_percent: Decimal | None
    expenses_change_percent: Decimal | None
    history: list[MonthOut]
    categories: dict[str, DecimalOut]
    methods: dict[str, DecimalOut]


class CatalogOut(BaseModel):
    categories: list[str]
    methods: list[str]


class HealthOut(BaseModel):
    status: str
