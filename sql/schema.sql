DROP VIEW IF EXISTS v_trips;
DROP TABLE IF EXISTS fact_trips;
DROP TABLE IF EXISTS dim_zone;

CREATE TABLE dim_zone (
    zone_id  INTEGER PRIMARY KEY,
    zone     TEXT NOT NULL,
    borough  TEXT NOT NULL,
    UNIQUE (zone, borough)
);

CREATE TABLE fact_trips (
    trip_id         INTEGER PRIMARY KEY,
    pickup          TIMESTAMP NOT NULL,
    dropoff         TIMESTAMP NOT NULL CHECK (dropoff > pickup),
    passengers      SMALLINT NOT NULL CHECK (passengers > 0),
    distance        NUMERIC(8,2) NOT NULL CHECK (distance > 0),
    fare            NUMERIC(8,2) NOT NULL,
    tip             NUMERIC(8,2) NOT NULL,
    tolls           NUMERIC(8,2) NOT NULL,
    total           NUMERIC(8,2) NOT NULL,
    color           VARCHAR(10) NOT NULL,
    payment         VARCHAR(20) NOT NULL,
    pickup_zone_id  INTEGER NOT NULL REFERENCES dim_zone(zone_id),
    dropoff_zone_id INTEGER NOT NULL REFERENCES dim_zone(zone_id),
    duration_min    NUMERIC(8,2) NOT NULL,
    speed_mph       NUMERIC(8,2) NOT NULL,
    pickup_hour     SMALLINT NOT NULL,
    pickup_day      VARCHAR(10) NOT NULL
);

CREATE INDEX idx_trips_pickup ON fact_trips(pickup);
CREATE INDEX idx_trips_zone ON fact_trips(pickup_zone_id);

CREATE VIEW v_trips AS
SELECT f.*, p.zone AS pickup_zone, p.borough AS pickup_borough,
       d.zone AS dropoff_zone, d.borough AS dropoff_borough
FROM fact_trips f
JOIN dim_zone p ON p.zone_id = f.pickup_zone_id
JOIN dim_zone d ON d.zone_id = f.dropoff_zone_id;
