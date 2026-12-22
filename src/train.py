"""Part B: split and models."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from src.features import NOMINAL
from src.report import PROC

TARGET = "refund_requested"
CV = StratifiedKFold(5, shuffle=True, random_state=42)
SCORING = "average_precision"
DROP = ["order_id", "customer_id", "order_date", "city", "membership_level",
        "distance_band", "segment", TARGET] + NOMINAL

def load_split():
    """Returns Xtr, Xte, ytr, yte and the raw test rows."""
    df = pd.read_csv(PROC / "orders_model.csv")
    X = df.drop(columns=DROP).astype(float)
    for s in sorted(df.segment.unique()):
        X[f"segment_{s}"] = (df.segment == s).astype(float)
    y = df[TARGET]
    tr, te = train_test_split(df.index, test_size=0.2, stratify=y, random_state=42)
    return X.loc[tr], X.loc[te], y.loc[tr], y.loc[te], df.loc[te]

def base_models():
    return {
        "logistic_regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000, random_state=42)),
        "random_forest": RandomForestClassifier(oob_score=True, random_state=42),
        "xgboost": XGBClassifier(eval_metric="logloss", random_state=42, n_jobs=1),
    }

def metrics(y, prob, threshold=0.5):
    pred = (prob >= threshold).astype(int)
    return {"precision": float(precision_score(y, pred, zero_division=0)),
            "recall": float(recall_score(y, pred)), "f1": float(f1_score(y, pred)),
            "roc_auc": float(roc_auc_score(y, prob)),
            "cm": confusion_matrix(y, pred, labels=[0, 1]).ravel().tolist()}  # tn, fp, fn, tp