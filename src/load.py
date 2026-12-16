"""Load mərhələsi: təmizlənmiş məlumatı PostgreSQL-ə yazmaq."""
import pandas as pd
from sqlalchemy import create_engine, text

from config import DB_URL, ROOT


def split_tables(df: pd.DataFrame):
    pick = df[["pickup_zone", "pickup_borough"]].set_axis(["zone", "borough"], axis=1)
    drop = df[["dropoff_zone", "dropoff_borough"]].set_axis(["zone", "borough"], axis=1)
    zones = pd.concat([pick, drop]).drop_duplicates().sort_values(["borough", "zone"])
    zones.insert(0, "zone_id", range(1, len(zones) + 1))
    ids = zones.set_index(["zone", "borough"])["zone_id"]

    fact = df.copy()
    for side in ("pickup", "dropoff"):
        keys = pd.MultiIndex.from_frame(fact[[f"{side}_zone", f"{side}_borough"]])
        fact[f"{side}_zone_id"] = ids.reindex(keys).to_numpy()
    fact = fact.drop(columns=["pickup_zone", "dropoff_zone", "pickup_borough", "dropoff_borough"])
    fact.insert(0, "trip_id", range(1, len(fact) + 1))
    return zones, fact


def load(df: pd.DataFrame):
    engine = create_engine(DB_URL)
    zones, fact = split_tables(df)
    schema = (ROOT / "sql" / "schema.sql").read_text(encoding="utf-8")
    with engine.begin() as conn:  # bir tranzaksiya: ya hamısı, ya heç nə
        conn.exec_driver_sql(schema)
        zones.to_sql("dim_zone", conn, if_exists="append", index=False)
        fact.to_sql("fact_trips", conn, if_exists="append", index=False, chunksize=1000)
        count = conn.execute(text("SELECT COUNT(*) FROM fact_trips")).scalar()
    return engine, count
