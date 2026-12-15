from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None


def upgrade():
    op.create_table(
        "incident",
        sa.Column("id", sa.BigInteger, primary_key=True, autoincrement=False),
        sa.Column("team", sa.Integer, nullable=False),
        sa.Column("opened_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("closed", sa.Boolean, nullable=False),
    )


def downgrade():
    op.drop_table("incident")
