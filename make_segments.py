import pandas as pd
from src.segments import COLS, customer_table, explore_k, fit_segmenter
from src.report import PROC, md_table, emit

df = pd.read_csv(PROC / "orders_features.csv")
t = customer_table(df)
K = max(explore_k(t), key=lambda r: r[2])[0]  # check the elbow agrees
t["segment"] = fit_segmenter(t, K)
t[["customer_id", "segment"]].to_csv(PROC / "customer_segments.csv", index=False)
df = df.merge(t[["customer_id", "segment"]], on="customer_id", how="left")
df.to_csv(PROC / "orders_model.csv", index=False)
means = t.groupby("segment")[COLS].mean()
rows = [[s, int((t.segment == s).sum())] + [round(float(v), 1) for v in means.loc[s]]
        + [round(float(df[df.segment == s].refund_requested.mean() * 100), 2)] for s in means.index]
emit("segments", f"Chosen K = {K}", md_table(["segment", "customers"] + COLS + ["refund %"], rows),
     "TODO: give each segment a business name.")