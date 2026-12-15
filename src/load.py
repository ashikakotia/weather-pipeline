"""Load: write rows into Postgres. Safe to run many times (upsert)."""

import os

import psycopg
from dotenv import load_dotenv

load_dotenv()  # reads DATABASE_URL from the .env file

UPSERT_SQL = """
INSERT INTO raw_daily_weather (city, date, temp_max_c, temp_min_c, precipitation_mm)
VALUES (%(city)s, %(date)s, %(temp_max_c)s, %(temp_min_c)s, %(precipitation_mm)s)
ON CONFLICT (city, date) DO UPDATE SET
    temp_max_c       = EXCLUDED.temp_max_c,
    temp_min_c       = EXCLUDED.temp_min_c,
    precipitation_mm = EXCLUDED.precipitation_mm,
    loaded_at        = now();
"""


def upsert_rows(rows: list[dict]) -> int:
    """Insert new rows and update existing ones. Returns how many rows were sent."""
    if not rows:
        return 0
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.executemany(UPSERT_SQL, rows)
        # leaving the "with conn" block commits the transaction
    return len(rows)
