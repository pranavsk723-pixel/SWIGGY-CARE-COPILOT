from src.train import load_split, base_models, metrics
from src.report import md_table, emit

Xtr, Xte, ytr, yte, _ = load_split()
blocks = []
for name, m in base_models().items():
    tn, fp, fn, tp = metrics(yte, m.fit(Xtr, ytr).predict_proba(Xte)[:, 1])["cm"]
    blocks += [f"### {name}", md_table(["", "pred 0", "pred 1"], [["actual 0", tn, fp], ["actual 1", fn, tp]])]
emit("confusions", *blocks)