"""Part E: agent tools."""
import re
from functools import lru_cache
import pandas as pd
from src.predict import predict_one, RISK_THRESHOLD
from src.rag import retrieve
from src.report import PROC

@lru_cache
def _orders():
    return pd.read_csv(PROC / "orders_clean.csv").set_index("order_id", drop=False)

def _row(order_id):
    if not re.fullmatch(r"ORD\d{6}", str(order_id)):
        return None, {"error": "malformed order ID"}
    if order_id not in _orders().index:
        return None, {"error": "order not found"}
    return _orders().loc[order_id].to_dict(), None

def get_order_details(order_id):
    """Return the main facts of one order, or an error."""
    r, err = _row(order_id)
    if err:
        return err
    keys = ["order_id", "city", "payment_mode", "promised_eta_min", "actual_delivery_min",
            "order_value_inr", "membership_level"]
    return {**{k: r[k] for k in keys}, "delay_min": int(r["actual_delivery_min"] - r["promised_eta_min"])}

def check_delay_compensation(order_id):
    """Apply policy P01 to one order."""
    r, err = _row(order_id)
    if err:
        return err
    delay = int(r["actual_delivery_min"] - r["promised_eta_min"])
    amount = 100 if delay >= 60 else 50 if delay >= 30 else 0
    return {"delay_min": delay, "compensation_inr": amount, "policy_id": "P01"}

def predict_refund_risk(order_id):
    """Refund-risk probability from model v2."""
    r, err = _row(order_id)
    if err:
        return err
    r.pop("refund_requested", None)
    p = predict_one(r)
    return {"risk_probability": p, "flag": p >= RISK_THRESHOLD}

def search_policy(query):
    """Top-3 policy chunks for a query."""
    return {"results": [{"id": h["id"], "text": h["text"], "score": h["score"]} for h in retrieve(query)]}