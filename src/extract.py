"""Extract mərhələsi: CSV faylını DataFrame-ə yükləmək."""
import pandas as pd

from config import RAW_FILE

REQUIRED = {"pickup", "dropoff", "passengers", "distance", "fare", "tip", "tolls",
            "total", "color", "payment", "pickup_zone", "dropoff_zone",
            "pickup_borough", "dropoff_borough"}


def extract(path=RAW_FILE) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["pickup", "dropoff"])
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Sütunlar çatışmır: {sorted(missing)}")
    if len(df) < 5000:
        raise ValueError("Dataset 5000 qeyddən azdır")
    return df
