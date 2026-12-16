"""Transform mərhələsi: təmizləmə və yeni əlamətlər."""
import numpy as np
import pandas as pd

from config import MAX_DURATION_MIN, MAX_SPEED_MPH

TEXT_COLS = ["payment", "pickup_zone", "dropoff_zone", "pickup_borough", "dropoff_borough"]


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    df[TEXT_COLS] = df[TEXT_COLS].fillna("Unknown")
    return df
