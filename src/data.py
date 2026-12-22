"""Part A: reading, auditing and cleaning."""
import pandas as pd

def read_orders(path):
    return pd.read_csv(path)

def read_tickets(path):
    return pd.read_csv(path)

def audit_orders(df):
    return {"shape": df.shape, "dtypes": df.dtypes.astype(str).to_dict(),
            "missing": df.isna().sum().to_dict(), "duplicates": int(df.duplicated().sum()),
            "describe": df.describe()}

def iqr_fences(s):
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    return q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)

def clean_orders(df):
    out = df.drop_duplicates(keep="first").reset_index(drop=True)
    out["order_date"] = pd.to_datetime(out["order_date"], format="%d-%m-%Y")
    for col in ("restaurant_rating", "customer_age"):
        out[col] = out[col].fillna(out[col].median())
    lo, hi = iqr_fences(out["order_value_inr"])
    out["is_high_value_order"] = (out["order_value_inr"] < lo) | (out["order_value_inr"] > hi)
    return out