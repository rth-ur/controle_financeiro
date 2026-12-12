"""Initial owned finance schema; fixed categories are protected by a CHECK constraint."""

from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def identity():
    return [
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    ]


def owned():
    return [
        *identity(),
        sa.Column("user_id", sa.Uuid(), sa.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False),
    ]


def upgrade():
    op.create_table(
        "users",
        *identity(),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(254), nullable=False, unique=True),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("active", sa.Boolean(), nullable=False),
        sa.Column("token_version", sa.Integer(), nullable=False),
    )
    op.create_table(
        "transactions",
        *owned(),
        sa.Column("description", sa.String(200), nullable=False),
        sa.Column("value", sa.Numeric(14, 2), nullable=False),
        sa.Column("type", sa.String(7), nullable=False),
        sa.Column("method", sa.String(20), nullable=False),
        sa.Column("category", sa.String(32), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.CheckConstraint("value > 0 AND value <= 999999999999.99", name="ck_transaction_value"),
        sa.CheckConstraint("type IN ('receita','despesa')", name="ck_transaction_type"),
        sa.CheckConstraint(
            "method IN ('pix','cartao','debito','dinheiro','boleto','ted')", name="ck_transaction_method"
        ),
        sa.CheckConstraint(
            "category IN ('geral','alimentação','moradia','transporte','saúde','educação','lazer','assinaturas','vestuário','salário','freelance','investimentos','outros')",
            name="ck_transaction_category",
        ),
        sa.CheckConstraint("length(trim(description)) > 0", name="ck_transaction_description"),
    )
    op.create_index("ix_transactions_owner_date", "transactions", ["user_id", "date", "id"])
    op.create_table(
        "goals",
        *owned(),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("target", sa.Numeric(14, 2), nullable=False),
        sa.Column("current", sa.Numeric(14, 2), nullable=False),
        sa.Column("emoji", sa.String(32)),
        sa.CheckConstraint("target > 0 AND target <= 999999999999.99", name="ck_goal_target"),
        sa.CheckConstraint("current >= 0 AND current <= 999999999999.99", name="ck_goal_current"),
        sa.CheckConstraint("length(trim(name)) > 0", name="ck_goal_name"),
    )
    op.create_index("ix_goals_owner_created", "goals", ["user_id", "created_at", "id"])
    op.create_table(
        "events",
        *owned(),
        sa.Column("title", sa.String(150), nullable=False),
        sa.Column("type", sa.String(16), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("value", sa.Numeric(14, 2)),
        sa.Column("notes", sa.String(1000)),
        sa.CheckConstraint("value IS NULL OR (value >= 0 AND value <= 999999999999.99)", name="ck_event_value"),
        sa.CheckConstraint(
            "type IN ('salario','extra','fixo','recorrente','vencimento','outro')", name="ck_event_type"
        ),
        sa.CheckConstraint("length(trim(title)) > 0", name="ck_event_title"),
    )
    op.create_index("ix_events_owner_date", "events", ["user_id", "date", "id"])
    op.create_table(
        "login_buckets",
        sa.Column("key", sa.String(64), primary_key=True),
        sa.Column("window_start", sa.Integer(), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
    )
    op.create_table(
        "import_batches",
        *owned(),
        sa.Column("source", sa.String(200), nullable=False),
        sa.Column("digest", sa.String(64), nullable=False),
    )
    op.create_index("uq_import_owner_digest", "import_batches", ["user_id", "digest"], unique=True)


def downgrade():
    for table in ["import_batches", "login_buckets", "events", "goals", "transactions", "users"]:
        op.drop_table(table)
