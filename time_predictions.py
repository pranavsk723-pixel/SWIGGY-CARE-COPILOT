import time
import pandas as pd
from src.predict import predict_one, predict_batch
from src.report import PROC, DOCS, md_table

df = pd.read_csv(PROC / "orders_clean.csv")
rows = df.drop(columns="refund_requested").head(100).to_dict("records")
predict_one(rows[0])  # warm-up: load model once
t = time.perf_counter()
for r in rows:
    predict_one(r)
one = (time.perf_counter() - t) * 1000 / 100
t = time.perf_counter()
predict_batch(PROC / "orders_clean.csv", PROC / "risk_scores.csv")
total = (time.perf_counter() - t) * 1000
table = md_table(["mode", "orders", "total ms", "ms per order"],
                 [["real-time (average of 100)", 100, one * 100, one], ["batch", len(df), total, total / len(df)]])
text = "\n## Batch versus real-time\n\n" + table + "\n\n\n"
with open(DOCS / "api_log.md", "a", encoding="utf-8") as f:
    f.write(text)
print(text)