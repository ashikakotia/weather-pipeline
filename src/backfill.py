"""Backfill: load past years of history for every city, one year at a time.

Usage:  python -m src.backfill 2024-11-01 2026-11-10
"""

import logging
import sys
from datetime import date, timedelta

from src.config import CITIES
from src.extract import fetch_history, parse_daily
from src.load import upsert_rows

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logger = logging.getLogger("backfill")


def year_chunks(start: date, end: date):
    """Split a long date range into chunks of at most 365 days."""
    chunk_start = start
    while chunk_start <= end:
        chunk_end = min(chunk_start + timedelta(days=364), end)
        yield chunk_start, chunk_end
        chunk_start = chunk_end + timedelta(days=1)


def main(start_text: str, end_text: str) -> None:
    start, end = date.fromisoformat(start_text), date.fromisoformat(end_text)
    for city in CITIES:
        for chunk_start, chunk_end in year_chunks(start, end):
            payload = fetch_history(city, chunk_start.isoformat(), chunk_end.isoformat())
            rows = parse_daily(city["name"], payload)
            upsert_rows(rows)
            logger.info("%s %s to %s: %d rows", city["name"], chunk_start, chunk_end, len(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])