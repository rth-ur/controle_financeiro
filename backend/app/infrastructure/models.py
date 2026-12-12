from datetime import date, datetime, timezone
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Index, Integer, Numeric, String, Uuid
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


def utcnow():
    return datetime.now(timezone.utc)


class Identity:
    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)


class User(Identity, Base):
    __tablename__ = "users"
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    token_version: Mapped[int] = mapped_column(Integer, default=0)
    transactions: Mapped[list["Transaction"]] = relationship(back_populates="user", passive_deletes=True)
    goals: Mapped[list["Goal"]] = relationship(back_populates="user", passive_deletes=True)
    events: Mapped[list["CalendarEvent"]] = relationship(back_populates="user", passive_deletes=True)


class Owned(Identity):
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)


class Transaction(Owned, Base):
    __tablename__ = "transactions"
    description: Mapped[str] = mapped_column(String(200))
    value: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    type: Mapped[str] = mapped_column(String(7))
    method: Mapped[str] = mapped_column(String(20))
    category: Mapped[str] = mapped_column(String(32))
    date: Mapped[date] = mapped_column(Date)
    user: Mapped[User] = relationship(back_populates="transactions")
    __table_args__ = (
        CheckConstraint("value > 0 AND value <= 999999999999.99", name="ck_transaction_value"),
        CheckConstraint("type IN ('receita','despesa')", name="ck_transaction_type"),
        CheckConstraint("method IN ('pix','cartao','debito','dinheiro','boleto','ted')", name="ck_transaction_method"),
        CheckConstraint(
            "category IN ('geral','alimentação','moradia','transporte','saúde','educação','lazer','assinaturas','vestuário','salário','freelance','investimentos','outros')",
            name="ck_transaction_category",
        ),
        CheckConstraint("length(trim(description)) > 0", name="ck_transaction_description"),
        Index("ix_transactions_owner_date", "user_id", "date", "id"),
    )


class Goal(Owned, Base):
    __tablename__ = "goals"
    name: Mapped[str] = mapped_column(String(100))
    target: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    current: Mapped[Decimal] = mapped_column(Numeric(14, 2), default=Decimal("0"))
    emoji: Mapped[str | None] = mapped_column(String(32), nullable=True)
    user: Mapped[User] = relationship(back_populates="goals")
    __table_args__ = (
        CheckConstraint("target > 0 AND target <= 999999999999.99", name="ck_goal_target"),
        CheckConstraint("current >= 0 AND current <= 999999999999.99", name="ck_goal_current"),
        CheckConstraint("length(trim(name)) > 0", name="ck_goal_name"),
        Index("ix_goals_owner_created", "user_id", "created_at", "id"),
    )


class CalendarEvent(Owned, Base):
    __tablename__ = "events"
    title: Mapped[str] = mapped_column(String(150))
    type: Mapped[str] = mapped_column(String(16))
    date: Mapped[date] = mapped_column(Date)
    value: Mapped[Decimal | None] = mapped_column(Numeric(14, 2), nullable=True)
    notes: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    user: Mapped[User] = relationship(back_populates="events")
    __table_args__ = (
        CheckConstraint("value IS NULL OR (value >= 0 AND value <= 999999999999.99)", name="ck_event_value"),
        CheckConstraint("type IN ('salario','extra','fixo','recorrente','vencimento','outro')", name="ck_event_type"),
        CheckConstraint("length(trim(title)) > 0", name="ck_event_title"),
        Index("ix_events_owner_date", "user_id", "date", "id"),
    )


class LoginBucket(Base):
    __tablename__ = "login_buckets"
    key: Mapped[str] = mapped_column(String(64), primary_key=True)
    window_start: Mapped[int] = mapped_column(Integer)
    count: Mapped[int] = mapped_column(Integer, default=0)


class ImportBatch(Identity, Base):
    __tablename__ = "import_batches"
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    source: Mapped[str] = mapped_column(String(200))
    digest: Mapped[str] = mapped_column(String(64))
    __table_args__ = (Index("uq_import_owner_digest", "user_id", "digest", unique=True),)
