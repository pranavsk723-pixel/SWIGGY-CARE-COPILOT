import numpy as np
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from src.train import load_split, base_models
from src.predict import load_model
from src.report import md_table, emit

Xtr, Xte, ytr, yte, _ = load_split()
sc = StandardScaler().fit(Xtr)
rows = []
for name, ratio in [("l2", 0), ("l1", 1)]:
    m = LogisticRegression(l1_ratio=ratio, C=0.1, solver="saga",
                           max_iter=5000, random_state=42).fit(sc.transform(Xtr), ytr)
    zero = [c for c, w in zip(Xtr.columns, m.coef_[0]) if w == 0]
    rows.append([name, len(zero), ", ".join(zero) or "none"])
champ = load_model("v2")
rf = champ["model"] if champ["name"] == "random_forest" else base_models()["random_forest"].fit(Xtr, ytr)
top = np.argsort(rf.feature_importances_)[::-1][:10]
perm = permutation_importance(rf, Xte, yte, scoring="roc_auc", n_repeats=20, random_state=42)
emit("interpret", "Solver: saga, C=0.1 for both.",
     md_table(["penalty", "zero coefficients", "features removed"], rows),
     f"Random forest OOB score: {rf.oob_score_:.4f}",
     md_table(["feature", "impurity importance", "permutation mean", "permutation std"],
              [[Xtr.columns[i], float(rf.feature_importances_[i]), float(perm.importances_mean[i]),
                float(perm.importances_std[i])] for i in top]))
