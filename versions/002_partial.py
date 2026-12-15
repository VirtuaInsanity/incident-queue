from alembic import op

revision = "002"
down_revision = "001"


def upgrade():
    op.execute("""CREATE INDEX incident_open_team_time
                  ON incident (team, opened_at DESC, id DESC)
                  WHERE closed IS FALSE""")


def downgrade():
    op.drop_index("incident_open_team_time", table_name="incident")
