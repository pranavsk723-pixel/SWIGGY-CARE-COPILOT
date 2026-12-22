from datetime import date
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, cross_val_score
from src.train import load_split, base_models, metrics, CV, SCORING
from src.report import MODELS, md_table, emit

Xtr, Xte, ytr, yte, _ = load_split()
grid = {"n_estimators": [100, 200, 400], "max_depth": [4, 8, None], "min_samples_leaf": [1, 5, 15]}
dist = {"n_estimators": [100, 200, 300, 500], "max_depth": [2, 3, 4, 6],
        "learning_rate": [0.01, 0.03, 0.1, 0.2], "subsample": [0.7, 0.85, 1.0],
        "colsample_bytree": [0.6, 0.8, 1.0]}
searches = {
    "random_forest": GridSearchCV(RandomForestClassifier(oob_score=True, random_state=42), grid,
                                  cv=CV, scoring=SCORING, n_jobs=-1),
    "xgboost": RandomizedSearchCV(base_models()["xgboost"], dist, n_iter=20, cv=CV,
                                  scoring=SCORING, random_state=42, n_jobs=-1),
}
rows = []
for name, s in searches.items():
    s.fit(Xtr, ytr)
    r = metrics(yte, s.best_estimator_.predict_proba(Xte)[:, 1])
    rows.append([name, len(s.cv_results_["params"]), str(s.best_params_), float(s.best_score_),
                 r["precision"], r["recall"], r["f1"], r["roc_auc"]])
champ = max(searches, key=lambda n: searches[n].best_score_)

base = base_models()
cv = {n: cross_val_score(m, Xtr, ytr, cv=CV, scoring=SCORING).mean() for n, m in base.items()}
v1_name = max(cv, key=cv.get)
v1 = base[v1_name].fit(Xtr, ytr)
reg = []
for ver, name, model, params in [("v1", v1_name, v1, "defaults"),
                                 ("v2", champ, searches[champ].best_estimator_, str(searches[champ].best_params_))]:
    joblib.dump({"model": model, "features": list(Xtr.columns), "name": name}, MODELS / f"model_{ver}.pkl")
    r = metrics(yte, model.predict_proba(Xte)[:, 1])
    reg.append([f"model_{ver}.pkl", "data/processed/orders_model.csv", name, params,
                r["roc_auc"], r["f1"], date.today().isoformat()])
(MODELS / "model_registry.md").write_text("# Model registry\n\n" + md_table(
    ["file", "training data", "type", "hyperparameters", "test ROC AUC", "test F1", "date"], reg) + "\n",
    encoding="utf-8")
emit("tuning", f"Scoring: {SCORING}. TODO: justify for an imbalanced target.",
     md_table(["model", "combinations", "best_params_", "CV score", "precision", "recall", "F1", "ROC AUC"], rows),
     f"Champion (by CV score, not test score): {champ}. v1 baseline: {v1_name}.")