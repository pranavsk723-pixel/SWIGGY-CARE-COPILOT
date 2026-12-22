# Model registry

|file|training data|type|hyperparameters|test ROC AUC|test F1|date|
|-|-|-|-|-|-|-|
|model\_v1.pkl|data/processed/orders\_model.csv|logistic\_regression|defaults|0.7901|0.3429|2026-12-22|
|model\_v2.pkl|data/processed/orders\_model.csv|xgboost|{'subsample': 0.85, 'n\_estimators': 300, 'max\_depth': 2, 'learning\_rate': 0.03, 'colsample\_bytree': 0.6}|0.7871|0.3238|2026-12-22|



