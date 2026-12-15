import subprocess
import sys

from fastapi.testclient import TestClient
from sqlalchemy import text

from app import app, engine

client = TestClient(app)


def test_bad_limit():
    assert client.get("/teams/42/open?limit=51").status_code == 422


def test_seeded_queue():
    response = client.get("/teams/42/open?limit=3")
    assert response.status_code == 200
    assert [row["id"] for row in response.json()] == [99042, 98042, 97042]
    assert client.get("/teams/100/open").json() == []


def test_index_present():
    with engine.connect() as conn:
        assert conn.scalar(text("SELECT to_regclass('incident_open_team_time')"))


def test_seed_guard():
    duplicate = subprocess.run([sys.executable, "measure.py", "--seed"],
                               capture_output=True, text=True)
    assert duplicate.returncode != 0
    assert "empty demo table" in duplicate.stderr
