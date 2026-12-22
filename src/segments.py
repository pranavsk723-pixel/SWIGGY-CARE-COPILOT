"""Part B: customer segmentation."""
import joblib
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from src.report import MODELS, PROC

COLS = ["orders_last_90d", "avg_order_value_inr", "customer_tenure_days"]

def customer_table(df):
    return df.groupby("customer_id", as_index=False)[COLS].first()

def explore_k(table):
    X = StandardScaler().fit_transform(table[COLS])
    rows = []
    for k in range(2, 7):
        km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
        rows.append([k, float(km.inertia_), float(silhouette_score(X, km.labels_))])
    return rows

def fit_segmenter(table, k):
    scaler = StandardScaler().fit(table[COLS])
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(scaler.transform(table[COLS]))
    joblib.dump({"scaler": scaler, "kmeans": km}, MODELS / "segmenter.pkl")
    return km.labels_

def assign_segments(df):
    """Look up by customer_id; a new customer is assigned by the saved K-Means."""
    known = pd.read_csv(PROC / "customer_segments.csv").set_index("customer_id")["segment"]
    seg = df["customer_id"].map(known)
    if seg.isna().any():
        m = joblib.load(MODELS / "segmenter.pkl")
        new = seg.isna()
        seg.loc[new] = m["kmeans"].predict(m["scaler"].transform(df.loc[new, COLS]))
    return seg.astype(int)