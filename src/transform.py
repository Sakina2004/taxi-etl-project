"""Transform mərhələsi: təmizləmə və yeni əlamətlər."""
import numpy as np
import pandas as pd

from config import MAX_DURATION_MIN, MAX_SPEED_MPH

TEXT_COLS = ["payment", "pickup_zone", "dropoff_zone", "pickup_borough", "dropoff_borough"]


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    df[TEXT_COLS] = df[TEXT_COLS].fillna("Unknown")
    return df


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["duration_min"] = (df["dropoff"] - df["pickup"]).dt.total_seconds() / 60
    hours = df["duration_min"].to_numpy() / 60
    df["speed_mph"] = np.divide(df["distance"].to_numpy(), hours,
                                out=np.zeros(len(df)), where=hours > 0)
    df["pickup_hour"] = df["pickup"].dt.hour
    df["pickup_day"] = df["pickup"].dt.day_name()
    return df


def remove_invalid(df: pd.DataFrame):
    """Məntiqi cəhətdən yanlış sətirləri silir və hər qayda üzrə sayı qaytarır."""
    rules = {
        "sərnişin sayı 0": df["passengers"] <= 0,
        "məsafə 0": df["distance"] <= 0,
        "müddət <= 0 və ya çox uzun": (df["duration_min"] <= 0) | (df["duration_min"] > MAX_DURATION_MIN),
        "qeyri-real sürət": df["speed_mph"] > MAX_SPEED_MPH,
    }
    report = {name: int(mask.sum()) for name, mask in rules.items()}
    bad = np.logical_or.reduce([m.to_numpy() for m in rules.values()])
    return df.loc[~bad].reset_index(drop=True), report


def transform(df: pd.DataFrame):
    return remove_invalid(add_features(fill_missing(df)))
