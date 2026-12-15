-- Q0. How many days of data does each city have?
SELECT city, COUNT(*) AS days
FROM raw_daily_weather
GROUP BY city
ORDER BY city;   

-- Q1. What is each city's average daily max temperature?
SELECT city, ROUND(AVG(temp_max_c),2) AS avg_temp_max
FROM raw_daily_weather
GROUP BY city
ORDER BY city;

-- Q2. What was the hottest day in each city?
WITH hottest_day_data AS (SELECT city, 
RANK() OVER(
PARTITION BY city
ORDER BY date) AS rank_hottest_day,
MAX(temp_max_c) AS hottest_temp, date AS hottest_day
FROM raw_daily_weather
GROUP BY city, date
ORDER BY city, hottest_temp DESC)

SELECT city, hottest_temp, hottest_day
FROM hottest_day_data
WHERE rank_hottest_day = 3;