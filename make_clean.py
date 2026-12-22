from src.data import read_orders, clean_orders
from src.report import RAW, PROC

df = clean_orders(read_orders(RAW / "orders.csv"))
df.to_csv(PROC / "orders_clean.csv", index=False)
print("shape", df.shape, "| missing", int(df.isna().sum().sum()), "| unique ids", df.order_id.is_unique,
      "| high value", int(df.is_high_value_order.sum()))