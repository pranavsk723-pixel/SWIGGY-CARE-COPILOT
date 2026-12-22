from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score
from src.train import load_split, base_models, metrics, CV
from src.report import md_table, emit

Xtr, Xte, ytr, yte, _ = load_split()
rows = []
for name, m in base_models().items():
    cv = cross_val_score(m, Xtr, ytr, cv=CV, scoring="roc_auc")
    m.fit(Xtr, ytr)
    r = metrics(yte, m.predict_proba(Xte)[:, 1])
    train_auc = float(roc_auc_score(ytr, m.predict_proba(Xtr)[:, 1]))
    rows.append([name, r["precision"], r["recall"], r["f1"], r["roc_auc"],
                 float(cv.mean()), float(cv.std()), train_auc, train_auc - float(cv.mean())])
emit("ensembles", md_table(["model", "precision", "recall", "F1", "test AUC", "CV AUC mean",
                            "CV AUC std", "train AUC", "train-CV gap"], rows),
     "TODO: for each model, say whether the gap suggests overfitting.")