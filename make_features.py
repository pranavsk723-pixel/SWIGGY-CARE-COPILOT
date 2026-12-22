import pandas as pd
from src.features import build_features
from src.report import PROC

df = build_features(pd.read_csv(PROC / "orders_clean.csv"))
df.to_csv(PROC / "orders_features.csv", index=False)
print("shape", df.shape)
print(df.distance_band.value_counts())