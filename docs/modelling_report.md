### PART B:







#### \#### Task 1:







| K | inertia | silhouette |



|---|---|---|



| 2 | 1473.6338 | 0.5337 |



| 3 | 465.9061 | 0.7000 |



| 4 | 362.4480 | 0.5825 |



| 5 | 305.2331 | 0.5777 |



| 6 | 260.3505 | 0.4919 |







K choice: I chose K = 3 because it has the highest silhouette score (0.7000). Inertia drops sharply up to K = 3 and more slowly after it, so more clusters add little.







Chosen K = 3







| segment | customers | orders\\\_last\\\_90d | avg\\\_order\\\_value\\\_inr | customer\\\_tenure\\\_days | refund % |



|---|---|---|---|---|---|



| 0 | 366 | 2.2000 | 325.9000 | 61.0000 | 11.4100 |



| 1 | 412 | 14.0000 | 278.6000 | 704.6000 | 9.9000 |



| 2 | 270 | 5.1000 | 740.0000 | 511.0000 | 12.7800 |







|Profile in the table	|Segment name|



|About 14 orders, about INR 280, long tenure	|Loyal frequent regulars|



|About 5 orders, about INR 750	|High-value occasional buyers|



|About 2 orders, short tenure	|New, low-frequency customers|







\#### Task 2 and 3:



| part | no refund | refund |



|---|---|---|



| train | 2858 | 342 |



| test | 715 | 85 |







Always 'no refund' accuracy: 0.8938. 







|  | pred 0 | pred 1 |



|---|---|---|



| actual 0 | 713 | 2 |



| actual 1 | 67 | 18 |







| precision | recall | F1 | ROC AUC |



|---|---|---|---|



| 0.9000 | 0.2118 | 0.3429 | 0.7901 |







Accuracy: Only 10.675% of orders are refunds, so always predicting "no refund" scores about 89%. It catches no refunds, so accuracy is misleading.



\#### 



\#### Task 4:



| model | precision | recall | F1 | test AUC | CV AUC mean | CV AUC std | train AUC | train-CV gap |



|---|---|---|---|---|---|---|---|---|



| logistic\\\_regression | 0.9000 | 0.2118 | 0.3429 | 0.7901 | 0.7636 | 0.0245 | 0.7867 | 0.0230 |



| random\\\_forest | 0.9412 | 0.1882 | 0.3137 | 0.7405 | 0.7252 | 0.0175 | 1.0000 | 0.2748 |



| xgboost | 0.6296 | 0.2000 | 0.3036 | 0.6929 | 0.7169 | 0.0311 | 1.0000 | 0.2831 |







Overfitting:



logistic\\\_regression - there is a gap of 0.0231 - no meaningful overfitting



random\\\_forest  -  there is a gap of 0.2748 - overfits strongly



xgboost -  there is a gap of 0.2831 - overfits strongly







confusion matrices:



\\### logistic\\\_regression







|  | pred 0 | pred 1 |



|---|---|---|



| actual 0 | 713 | 2 |



| actual 1 | 67 | 18 |







\\### random\\\_forest







|  | pred 0 | pred 1 |



|---|---|---|



| actual 0 | 714 | 1 |



| actual 1 | 69 | 16 |







\\### xgboost







|  | pred 0 | pred 1 |



|---|---|---|



| actual 0 | 705 | 10 |



| actual 1 | 68 | 17 |











\#### Task 5:



Scoring: I used average precision because it measures how well the rare refund class is ranked.







| model | combinations | best\\\_params\\\_ | CV score | precision | recall | F1 | ROC AUC |



|---|---|---|---|---|---|---|---|



| random\\\_forest | 27 | {'max\\\_depth': 8, 'min\\\_samples\\\_leaf': 5, 'n\\\_estimators': 200} | 0.4001 | 1.0000 | 0.1882 | 0.3168 | 0.7796 |



| xgboost | 20 | {'subsample': 0.85, 'n\\\_estimators': 300, 'max\\\_depth': 2, 'learning\\\_rate': 0.03, 'colsample\\\_bytree': 0.6} | 0.4161 | 0.8500 | 0.2000 | 0.3238 | 0.7871 |







Champion (by CV score, not test score): xgboost. v1 baseline: logistic\\\_regression.







\#### Task 6:



| threshold | TN | FP | FN | TP | precision | recall | F1 | cost INR |



|---|---|---|---|---|---|---|---|---|



| 0.2000 | 645 | 70 | 47 | 38 | 0.3519 | 0.4471 | 0.3938 | 6690 |



| 0.3000 | 695 | 20 | 56 | 29 | 0.5918 | 0.3412 | 0.4328 | 7020 |



| 0.4000 | 708 | 7 | 62 | 23 | 0.7667 | 0.2706 | 0.4000 | 7545 |



| 0.5000 | 712 | 3 | 68 | 17 | 0.8500 | 0.2000 | 0.3238 | 8205 |







RISK\\\_THRESHOLD = 0.2. Limitation: this was chosen on the test set, so its cost estimate is optimistic.











\#### Task 7:



Solver: saga, C=0.1 for both.







| penalty | zero coefficients | features removed |



|---|---|---|



| l2 | 0 | none |



| l1 | 24 | order\\\_value\\\_inr, delivery\\\_distance\\\_km, promised\\\_eta\\\_min, customer\\\_age, customer\\\_tenure\\\_days, is\\\_high\\\_value\\\_order, order\\\_month, order\\\_dayofweek, is\\\_weekend, delay\\\_ratio, value\\\_per\\\_item, membership\\\_level\\\_code, city\\\_tier\\\_Metro, city\\\_tier\\\_Tier-2, cuisine\\\_category\\\_North Indian, cuisine\\\_category\\\_South Indian, payment\\\_mode\\\_Card, payment\\\_mode\\\_Cash on Delivery, payment\\\_mode\\\_Wallet, weather\\\_Clear, weather\\\_Rain, segment\\\_0, segment\\\_1, segment\\\_2 |







Random forest OOB score: 0.9044







| feature | impurity importance | permutation mean | permutation std |



|---|---|---|---|



| delay\\\_ratio | 0.1097 | 0.0413 | 0.0149 |



| delay\\\_min | 0.1096 | 0.0355 | 0.0156 |



| actual\\\_delivery\\\_min | 0.0868 | 0.0142 | 0.0121 |



| delivery\\\_distance\\\_km | 0.0586 | 0.0011 | 0.0073 |



| value\\\_per\\\_item | 0.0564 | -0.0056 | 0.0072 |



| restaurant\\\_rating | 0.0545 | 0.0160 | 0.0086 |



| customer\\\_tenure\\\_days | 0.0536 | 0.0017 | 0.0054 |



| order\\\_value\\\_inr | 0.0533 | -0.0038 | 0.0092 |



| avg\\\_order\\\_value\\\_inr | 0.0509 | 0.0001 | 0.0096 |



| promised\\\_eta\\\_min | 0.0467 | -0.0056 | 0.0087 |







The top features make business sense: longer delays (delay\\\_ratio, delay\\\_min, actual\\\_delivery\\\_min) and restaurant\\\_rating are plausible drivers of refund requests, and these four have the largest permutation importances. delivery\\\_distance\\\_km, value\\\_per\\\_item, customer\\\_tenure\\\_days, order\\\_value\\\_inr, avg\\\_order\\\_value\\\_inr and promised\\\_eta\\\_min carry no clear signal, because their permutation importance is near zero or negative despite their impurity importance.







Using the saga solver with C=0.1, L2 set no coefficients exactly to zero, while L1 set 24 to zero (listed in the table above). L1 dropping delay\\\_ratio does not mean delay is unimportant, as delay\\\_ratio overlaps strongly with other delay information such as delay\\\_min.







\#### Task 8:



| group | n | positives | predicted risky share | recall | precision |



|---|---|---|---|---|---|



| Metro | 634 | 67 | 0.1199 | 0.4328 | 0.3816 |



| Tier-2 | 166 | 18 | 0.1928 | 0.5000 | 0.2812 |



| absolute gap |  |  | 0.0729 | 0.0672 | 0.1003 |











Test-set sample sizes are Metro 634 orders (67 positives) and Tier-2 166 orders (18 positives). The demographic parity gap is 0.0729: 19.28% of Tier-2 orders are flagged as risky against 11.99% of Metro orders, although actual refund rates are similar (10.8% and 10.6%). I consider this acceptable for proactive checks, since a flag only triggers a review and does not penalise the customer, but it should be monitored.







The recall gap is 0.0672 (Tier-2 0.5000, Metro 0.4328), which I consider acceptable because one Tier-2 order changes recall by about 0.056. The precision gap is 0.1003 (Metro 0.3816, Tier-2 0.2812), which I do not consider acceptable, as more Tier-2 checks are unnecessary. As a mitigation, I would try a separate Tier-2 threshold, chosen by cross-validation on the training data, and check its effect on recall. These gaps are indicative only, because Tier-2 has just 18 positive test orders.



