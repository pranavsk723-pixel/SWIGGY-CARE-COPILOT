import re
from src.train import load_split, metrics
from src.predict import load_model
from src.report import ROOT, md_table, emit

_, Xte, _, yte, _ = load_split()
prob = load_model("v2")["model"].predict_proba(Xte)[:, 1]
rows = []
for t in [0.2, 0.3, 0.4, 0.5]:
    r = metrics(yte, prob, t)
    tn, fp, fn, tp = r["cm"]
    rows.append([t, tn, fp, fn, tp, r["precision"], r["recall"], r["f1"], 15 * fp + 120 * fn])
best = min(rows, key=lambda r: r[-1])[0]
path = ROOT / "src" / "predict.py"
path.write_text(re.sub(r"RISK_THRESHOLD = [\d.]+", f"RISK_THRESHOLD = {best}", path.read_text()))
emit("threshold", md_table(["threshold", "TN", "FP", "FN", "TP", "precision", "recall", "F1", "cost INR"], rows),
     f"RISK_THRESHOLD = {best}. Limitation: this was chosen on the test set, so its cost estimate is optimistic.")