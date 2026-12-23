import pandas as pd
from src.segments import customer_table, explore_k
from src.report import PROC, md_table, emit

t = customer_table(pd.read_csv(PROC / "orders_features.csv"))
emit("k_search", f"Customers: {len(t)}", md_table(["K", "inertia", "silhouette"], explore_k(t)))
    