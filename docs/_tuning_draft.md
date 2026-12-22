Scoring: average_precision.

| model | combinations | best_params_ | CV score | precision | recall | F1 | ROC AUC |
|---|---|---|---|---|---|---|---|
| random_forest | 27 | {'max_depth': 8, 'min_samples_leaf': 5, 'n_estimators': 200} | 0.4001 | 1.0000 | 0.1882 | 0.3168 | 0.7796 |
| xgboost | 20 | {'subsample': 0.85, 'n_estimators': 300, 'max_depth': 2, 'learning_rate': 0.03, 'colsample_bytree': 0.6} | 0.4161 | 0.8500 | 0.2000 | 0.3238 | 0.7871 |

Champion (by CV score, not test score): xgboost. v1 baseline: logistic_regression.
