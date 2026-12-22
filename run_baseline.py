from src.train import load_split, base_models, metrics
from src.report import md_table, emit

Xtr, Xte, ytr, yte, _ = load_split()
m = base_models()["logistic_regression"].fit(Xtr, ytr)
r = metrics(yte, m.predict_proba(Xte)[:, 1])
tn, fp, fn, tp = r["cm"]
emit("baseline",
     md_table(["part", "no refund", "refund"], [["train", int((ytr == 0).sum()), int(ytr.sum())],
                                                ["test", int((yte == 0).sum()), int(yte.sum())]]),
     f"Always 'no refund' accuracy: {1 - yte.mean():.4f}. TODO: two sentences on why accuracy is poor.",
     md_table(["", "pred 0", "pred 1"], [["actual 0", tn, fp], ["actual 1", fn, tp]]),
     md_table(["precision", "recall", "F1", "ROC AUC"], [[r["precision"], r["recall"], r["f1"], r["roc_auc"]]]))