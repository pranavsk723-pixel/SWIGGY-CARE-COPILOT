import pandas as pd
from src.predict import load_model, predict_one, predict_batch, RISK_THRESHOLD
from src.report import PROC

load_model("v1"); load_model("v2")
batch = predict_batch(PROC / "orders_clean.csv", PROC / "risk_scores.csv")
df = pd.read_csv(PROC / "orders_clean.csv").head(20)
one = [predict_one(r) for r in df.drop(columns="refund_requested").to_dict("records")]
diff = max(abs(a - b) for a, b in zip(one, batch[:20]))
print("max difference:", diff, "| threshold:", RISK_THRESHOLD)
assert diff < 1e-9