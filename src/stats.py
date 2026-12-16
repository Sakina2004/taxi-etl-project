"""NumPy ilə statistik göstəricilər və IQR üsulu."""
import numpy as np
import pandas as pd

NUM_COLS = ["distance", "duration_min", "fare", "tip", "total", "speed_mph"]


def describe(df: pd.DataFrame) -> pd.DataFrame:
    rows = {}
    for col in NUM_COLS:
        x = df[col].to_numpy(dtype=float)
        q1, med, q3 = np.percentile(x, [25, 50, 75])
        upper = q3 + 1.5 * (q3 - q1)
        rows[col] = {"mean": np.mean(x), "median": med, "std": np.std(x, ddof=1),
                     "min": np.min(x), "max": np.max(x), "q1": q1, "q3": q3,
                     "outliers": int(np.sum(x > upper))}
    return pd.DataFrame(rows).T.round(2)
