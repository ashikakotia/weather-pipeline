"""1. Rows per city: about 740 each."""
SELECT city, COUNT(*) AS days, MIN(date) AS first_day, MAX(date) AS last_day
FROM raw_daily_weather
GROUP BY city
ORDER BY city;

"""2. Missing dates per city: should return no rows."""
WITH bounds AS (
    SELECT city, MIN(date) AS first_day, MAX(date) AS last_day
    FROM raw_daily_weather
    GROUP BY city
),
calendar AS (
    SELECT b.city, d::date AS date
    FROM bounds b
    CROSS JOIN LATERAL generate_series(b.first_day, b.last_day, interval '1 day') AS d
)
SELECT c.city, c.date
FROM calendar c
LEFT JOIN raw_daily_weather r ON r.city = c.city AND r.date = c.date
WHERE r.date IS NULL
ORDER BY c.city, c.date;

"""3. Missing values per column."""
SELECT COUNT(*) FILTER (WHERE temp_max_c IS NULL)       AS null_max,
       COUNT(*) FILTER (WHERE temp_min_c IS NULL)       AS null_min,
       COUNT(*) FILTER (WHERE precipitation_mm IS NULL) AS null_rain
FROM raw_daily_weather;

"""4. Impossible values: min above max. Should be 0."""
SELECT COUNT(*) FROM raw_daily_weather WHERE temp_min_c > temp_max_c;