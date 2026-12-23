from src.data import read_orders, audit_orders
from src.report import RAW, md_table, emit

a = audit_orders(read_orders(RAW / "orders.csv"))
desc = a["describe"].round(3)
text = ["# Data audit", f"Raw shape: {a['shape']}. Fully duplicated rows: {a['duplicates']}.",
        md_table(["column", "dtype", "missing"], [(c, t, a["missing"][c]) for c, t in a["dtypes"].items()]),
        md_table(["statistic"] + list(desc.columns), [[i] + list(desc.loc[i]) for i in desc.index]),]
      
emit("data_audit", *text)