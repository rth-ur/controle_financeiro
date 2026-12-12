from datetime import datetime
from decimal import Decimal
from zoneinfo import ZoneInfo

from sqlalchemy import func, select

from ..domain.errors import AppError
from ..domain.rules import month_bounds, percent, shift_month
from ..infrastructure.models import Transaction
from ..infrastructure.repositories import OwnedRepository


class FinanceService:
    def __init__(self, session, model, user_id):
        self.session = session
        self.repository = OwnedRepository(session, model, user_id)

    def create(self, values):
        item = self.repository.add(values)
        self.session.commit()
        self.session.refresh(item)
        return item

    def update(self, identifier, values):
        item = self.repository.get(identifier)
        for key, value in values.items():
            setattr(item, key, value)
        self.session.commit()
        self.session.refresh(item)
        return item

    def delete(self, identifier):
        self.session.delete(self.repository.get(identifier))
        self.session.commit()


def validate_range(date_from, date_to):
    if date_from and date_to and date_from > date_to:
        raise AppError(422, "invalid_range", "Data inicial deve anteceder a data final.")


def summary(session, user_id, month=None):
    month = month or datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y-%m")
    try:
        first, last = month_bounds(month)
        if first.year < 2:
            raise ValueError("History would predate year 1")
    except ValueError:
        raise AppError(422, "invalid_month", "Mês inválido; use YYYY-MM (ano >= 0002).") from None

    def totals(start, end):
        rows = session.execute(
            select(Transaction.type, func.sum(Transaction.value))
            .where(
                Transaction.user_id == user_id,
                Transaction.date >= start,
                Transaction.date <= end,
            )
            .group_by(Transaction.type)
        ).all()
        values = dict(rows)
        income, expenses = values.get("receita", Decimal("0")), values.get("despesa", Decimal("0"))
        return {"income": income, "expenses": expenses, "balance": income - expenses}

    current = totals(first, last)
    history = []
    for offset in range(-5, 1):
        day = shift_month(first, offset)
        label = f"{day.year:04d}-{day.month:02d}"
        start, end = month_bounds(label)
        history.append({"month": label, **totals(start, end)})
    previous = history[-2]

    def grouped(column, expenses_only=False):
        query = select(column, func.sum(Transaction.value)).where(
            Transaction.user_id == user_id,
            Transaction.date >= first,
            Transaction.date <= last,
        )
        if expenses_only:
            query = query.where(Transaction.type == "despesa")
        return dict(session.execute(query.group_by(column).order_by(column)).all())

    return {
        "month": month,
        "date_from": first,
        "date_to": last,
        **current,
        "savings_rate": percent(current["balance"], current["income"]),
        "balance_change": current["balance"] - previous["balance"],
        "income_change_percent": percent(current["income"] - previous["income"], previous["income"]),
        "expenses_change_percent": percent(current["expenses"] - previous["expenses"], previous["expenses"]),
        "history": history,
        "categories": grouped(Transaction.category, True),
        "methods": grouped(Transaction.method),
    }
