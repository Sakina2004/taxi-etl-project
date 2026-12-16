-- name: borough_revenue
SELECT pickup_borough, COUNT(*) AS trips, ROUND(SUM(total),2) AS revenue,
       ROUND(AVG(total),2) AS avg_total,
       ROUND(100.0*SUM(total)/SUM(SUM(total)) OVER (),2) AS revenue_share_pct
FROM v_trips GROUP BY pickup_borough ORDER BY revenue DESC;

-- name: hourly_demand
SELECT pickup_hour, COUNT(*) AS trips, ROUND(AVG(speed_mph),2) AS avg_speed,
       RANK() OVER (ORDER BY COUNT(*) DESC) AS demand_rank
FROM v_trips GROUP BY pickup_hour ORDER BY pickup_hour;

-- name: payment_compare
SELECT color, payment, COUNT(*) AS trips, ROUND(AVG(fare),2) AS avg_fare,
       ROUND(AVG(tip),2) AS avg_tip,
       ROUND(100.0*SUM(tip)/NULLIF(SUM(fare),0),2) AS tip_pct
FROM v_trips GROUP BY color, payment ORDER BY color, trips DESC;

-- name: top_zones
WITH z AS (
    SELECT pickup_borough, pickup_zone, COUNT(*) AS trips, SUM(total) AS revenue
    FROM v_trips WHERE pickup_borough <> 'Unknown'
    GROUP BY pickup_borough, pickup_zone
), r AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY pickup_borough ORDER BY trips DESC) AS rnk FROM z
)
SELECT pickup_borough, rnk, pickup_zone, trips, ROUND(revenue,2) AS revenue
FROM r WHERE rnk <= 3 ORDER BY pickup_borough, rnk, pickup_zone;

-- name: color_compare
SELECT color, COUNT(*) AS trips, ROUND(AVG(distance),2) AS avg_distance,
       ROUND(AVG(duration_min),2) AS avg_duration, ROUND(AVG(total),2) AS avg_total,
       ROUND(SUM(total)/SUM(distance),2) AS revenue_per_mile
FROM v_trips GROUP BY color ORDER BY trips DESC;
