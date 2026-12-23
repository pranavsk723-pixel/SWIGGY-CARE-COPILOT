"""Part A: feature engineering (no scaling here)."""
from functools import lru_cache
import numpy as np
import pandas as pd
from src.report import RAW

NOMINAL = ["city_tier", "cuisine_category", "payment_mode", "weather"]
MEMBERSHIP = {"Basic": 0, "Silver": 1, "Gold": 2}
BAND_EDGES = [0, 2, 4, 6, 9, np.inf]
BAND_LABELS = ["0-2km", "2-4km", "4-6km", "6-9km", "9km+"]

@lru_cache
def categories():
    """Fixed category lists, so a single row gets the same columns as the full table."""
    raw = pd.read_csv(RAW / "orders.csv", usecols=NOMINAL)
    return {c: sorted(raw[c].dropna().unique()) for c in NOMINAL}

def build_features(df):
    out = df.copy().reset_index(drop=True)
    out["order_date"] = pd.to_datetime(out["order_date"], format="ISO8601")
    out["order_month"] = out["order_date"].dt.month
    out["order_dayofweek"] = out["order_date"].dt.dayofweek
    out["is_weekend"] = (out["order_dayofweek"] >= 5).astype(int)
    out["delay_min"] = out["actual_delivery_min"] - out["promised_eta_min"]
    out["delay_ratio"] = out["delay_min"] / out["promised_eta_min"]
    out["value_per_item"] = out["order_value_inr"] / out["items_count"]
    out["distance_band"] = pd.cut(out["delivery_distance_km"], bins=BAND_EDGES,
                                  labels=BAND_LABELS, include_lowest=True).astype(str)
    out["membership_level_code"] = out["membership_level"].map(MEMBERSHIP)
    for col, values in categories().items():
        for v in values:
            out[f"{col}_{v}"] = (out[col] == v).astype(int)
    return out
