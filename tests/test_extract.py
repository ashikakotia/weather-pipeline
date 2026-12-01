import json
from pathlib import Path

from src.extract import parse_daily

SAMPLE = json.loads((Path(__file__).parent / "sample_response.json").read_text())


def test_one_row_per_date():
    rows = parse_daily("New York", SAMPLE)
    assert len(rows) == len(SAMPLE["daily"]["time"])


def test_rows_have_all_columns():
    rows = parse_daily("New York", SAMPLE)
    expected = {"city", "date", "temp_max_c", "temp_min_c", "precipitation_mm"}
    assert all(set(row) == expected for row in rows)


def test_city_name_is_set():
    rows = parse_daily("New York", SAMPLE)
    assert all(row["city"] == "New York" for row in rows)