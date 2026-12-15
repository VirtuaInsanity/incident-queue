import os

from fastapi import FastAPI, Query
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

engine = create_engine(make_url(os.environ["DATABASE_URL"]).set(drivername="postgresql+psycopg"))
app = FastAPI(title="Open incident queue")

QUEUE = """
SELECT id, opened_at
FROM incident
WHERE team = :team AND closed IS FALSE
ORDER BY opened_at DESC, id DESC
LIMIT :size
"""


@app.get("/teams/{team}/open")
def recent(team: int, limit: int = Query(default=10, ge=1, le=50)):
    with engine.connect() as conn:
        rows = conn.execute(text(QUEUE), {"team": team, "size": limit})
        return [dict(row) for row in rows.mappings()]
