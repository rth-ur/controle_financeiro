from sqlalchemy import func, select

from ..domain.errors import AppError


class OwnedRepository:
    """Every resource query starts with an owner predicate, including writes."""

    def __init__(self, session, model, user_id):
        self.session, self.model, self.user_id = session, model, user_id

    def query(self):
        return select(self.model).where(self.model.user_id == self.user_id)

    def get(self, identifier):
        item = self.session.scalar(self.query().where(self.model.id == identifier))
        if item is None:
            raise AppError(404, "not_found", "Recurso não encontrado.")
        return item

    def page(self, limit, offset, filters):
        query = self.query()
        for field, operator, value in filters:
            column = getattr(self.model, field)
            query = query.where({"eq": column == value, "ge": column >= value, "le": column <= value}[operator])
        total = self.session.scalar(select(func.count()).select_from(query.subquery()))
        order_column = self.model.date if hasattr(self.model, "date") else self.model.created_at
        items = self.session.scalars(
            query.order_by(order_column.desc(), self.model.id).limit(limit).offset(offset)
        ).all()
        return {"items": items, "total": total, "limit": limit, "offset": offset}

    def add(self, values):
        item = self.model(user_id=self.user_id, **values)
        self.session.add(item)
        return item
