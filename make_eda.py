from src.data import read_orders, clean_orders, iqr_fences
from src.report import RAW, DOCS, md_table

df = clean_orders(read_orders(RAW / "orders.csv"))
raw = read_orders(RAW / "orders.csv").drop_duplicates()
cols = ["order_value_inr", "delivery_distance_km", "actual_delivery_min", "restaurant_rating"]
five, outliers = [], []
for c in cols:
    s = raw[c].dropna()
    lo, hi = iqr_fences(s)
    five.append([c, s.min(), s.quantile(.25), s.median(), s.quantile(.75), s.max(), round(float(s.skew()), 3)])
    outliers.append([c, round(lo, 2), round(hi, 2), int(((s < lo) | (s > hi)).sum())])
corr = df.select_dtypes("number").corr()["refund_requested"].drop("refund_requested")
corr = corr.sort_values(key=abs, ascending=False)
parts = ["# EDA findings", "## (a) Five-number summaries",
         md_table(["column", "min", "Q1", "median", "Q3", "max", "skew"], five),
         f"Most skewed: {max(five, key=lambda r: abs(r[6]))[0]}. TODO: one-sentence reason.",
         "## (b) IQR outliers", md_table(["column", "lower", "upper", "count"], outliers),
         "## (c) Correlation with refund_requested",
         md_table(["column", "correlation"], [[i, float(v)] for i, v in corr.items()]), "## (d) Refund rates"]
for g in ["city_tier", "payment_mode", "weather"]:
    rate = df.groupby(g)["refund_requested"].mean() * 100
    parts.append(md_table([g, "refund rate %"], [[i, round(float(v), 3)] for i, v in rate.items()]))
text = "\n\n".join(parts) + "\n"
(DOCS / "eda_findings.md").write_text(text, encoding="utf-8")
print(text)