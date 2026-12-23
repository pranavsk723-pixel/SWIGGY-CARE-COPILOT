"""Parts B and F: load models, single and batch prediction."""
from functools import lru_cache
import joblib
import pandas as pd
from src.features import build_features
from src.report import MODELS
from src.segments import assign_segments

RISK_THRESHOLD = 0.2  # overwritten by run_threshold.py

@lru_cache
def load_model(version="v2"):
    return joblib.load(MODELS / f"model_{version}.pkl")

def _proba(df, version="v2"):
    bundle = load_model(version)
    f = build_features(df)
    seg = assign_segments(f)
    for col in bundle["features"]:
        if col.startswith("segment_"):
            f[col] = (seg == int(col.split("_")[1])).astype(int)
    return bundle["model"].predict_proba(f[bundle["features"]].astype(float))[:, 1].astype(float)

def predict_one(order_dict):
    return float(_proba(pd.DataFrame([order_dict]))[0])

def predict_batch(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    prob = _proba(df)
    pd.DataFrame({"order_id": df.order_id, "risk_probability": prob,
                  "flag": prob >= RISK_THRESHOLD}).to_csv(output_csv, index=False)
    return prob