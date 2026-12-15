"""Daily pipeline: fetch the last few days for every city and upsert them into Postgres."""

import logging
from pathlib import Path

from src.config import CITIES
from src.extract import fetch_daily, parse_daily
from src.load import upsert_rows

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_DIR / "pipeline.log"), logging.StreamHandler()],
)
logger = logging.getLogger("pipeline")


def run() -> None:
    total = 0
    for city in CITIES:
        try:
            rows = parse_daily(city["name"], fetch_daily(city))
            total += upsert_rows(rows)
            logger.info("%s: upserted %d rows", city["name"], len(rows))
        except Exception:
            # one bad city should not stop the others
            logger.exception("%s: failed", city["name"])
    logger.info("Done: %d rows upserted", total)


if __name__ == "__main__":
    run()