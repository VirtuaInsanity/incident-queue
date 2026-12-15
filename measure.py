import argparse

from sqlalchemy import text

from app import QUEUE, engine

SEED = """
INSERT INTO incident(id, team, opened_at, closed)
SELECT n, n % 100, timestamptz '2026-01-01 00:00:00+00'
       + (n / 300) * interval '1 minute', (n / 100) % 10 <> 0
FROM generate_series(1, 100000) AS n
"""


def measure(seed=False):
    with engine.begin() as conn:
        if seed:
            if conn.scalar(text("SELECT EXISTS (SELECT 1 FROM incident)")):
                raise ValueError("use --seed only on an empty demo table")
            conn.execute(text(SEED))
        conn.execute(text("ANALYZE incident"))
        plan = text("EXPLAIN (ANALYZE, BUFFERS, COSTS OFF, TIMING OFF) " + QUEUE)
        for line in conn.scalars(plan, {"team": 42, "size": 10}):
            print(line)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", action="store_true")
    measure(parser.parse_args().seed)
