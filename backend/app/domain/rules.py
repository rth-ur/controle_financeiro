from calendar import monthrange
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
import re

CATEGORIES = (
    "geral",
    "alimentação",
    "moradia",
    "transporte",
    "saúde",
    "educação",
    "lazer",
    "assinaturas",
    "vestuário",
    "salário",
    "freelance",
    "investimentos",
    "outros",
)
METHODS = ("pix", "cartao", "debito", "dinheiro", "boleto", "ted")
EVENT_TYPES = ("salario", "extra", "fixo", "recorrente", "vencimento", "outro")
MAX_MONEY = Decimal("999999999999.99")
CENT = Decimal("0.01")


def money(value: str) -> Decimal:
    """RN05: accept decimal strings only; never silently round input money."""
    if not isinstance(value, str) or len(value) > 32 or not re.fullmatch(r"\d+(?:\.\d+)?", value):
        raise ValueError("Informe um valor decimal com ponto, sem sinal ou expoente.")
    amount = Decimal(value)
    if amount > MAX_MONEY or amount != amount.quantize(CENT):
        raise ValueError("Valor fora do limite ou com fração de centavo.")
    return amount.quantize(CENT)


def percent(value: Decimal, base: Decimal) -> Decimal | None:
    if not base:
        return None
    return (100 * value / base).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def month_bounds(month: str) -> tuple[date, date]:
    if not re.fullmatch(r"\d{4}-\d{2}", month):
        raise ValueError("Use o formato YYYY-MM.")
    year, number = map(int, month.split("-"))
    # Leave room for the six-month history within Python/PostgreSQL date ranges.
    if year < 1:
        raise ValueError("Ano inválido.")
    return date(year, number, 1), date(year, number, monthrange(year, number)[1])


def shift_month(day: date, offset: int) -> date:
    index = day.year * 12 + day.month - 1 + offset
    return date(index // 12, index % 12 + 1, 1)
