"""add a required, unique email"""
from alembic import op
import sqlalchemy as sa

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("customers", sa.Column("email", sa.String(length=120), nullable=True))
    op.execute("UPDATE customers SET email = 'unknown-' || id || '@example.com'")
    with op.batch_alter_table("customers") as batch:
        batch.alter_column("email", existing_type=sa.String(length=120), nullable=False)
        batch.create_unique_constraint("uq_customers_email", ["email"])


def downgrade() -> None:
    with op.batch_alter_table("customers") as batch:
        batch.drop_constraint("uq_customers_email", type_="unique")
        batch.drop_column("email")
