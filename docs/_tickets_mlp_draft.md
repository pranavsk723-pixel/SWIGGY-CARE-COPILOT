Adam, lr=0.001, 150 epochs, dropout 0.3 and weight decay 1e-4.

| epoch | training loss |
|---|---|
| 10 | 1.6905 |
| 20 | 1.5210 |
| 30 | 1.2964 |
| 40 | 1.0421 |
| 50 | 0.7847 |
| 60 | 0.5766 |
| 70 | 0.4187 |
| 80 | 0.3254 |
| 90 | 0.2554 |
| 100 | 0.2089 |
| 110 | 0.1819 |
| 120 | 0.1566 |
| 130 | 0.1361 |
| 140 | 0.1268 |
| 150 | 0.1183 |

| category | precision | recall | F1 |
|---|---|---|---|
| app_or_account | 0.9375 | 1.0000 | 0.9677 |
| food_quality | 1.0000 | 0.9333 | 0.9655 |
| late_delivery | 1.0000 | 0.9667 | 0.9831 |
| payment_failure | 1.0000 | 1.0000 | 1.0000 |
| refund_status | 0.9677 | 1.0000 | 0.9836 |
| wrong_or_missing_item | 1.0000 | 1.0000 | 1.0000 |

Macro-F1: 0.9833

| true \ predicted | app_or_account | food_quality | late_delivery | payment_failure | refund_status | wrong_or_missing_item |
|---|---|---|---|---|---|---|
| app_or_account | 30 | 0 | 0 | 0 | 0 | 0 |
| food_quality | 1 | 28 | 0 | 0 | 1 | 0 |
| late_delivery | 1 | 0 | 29 | 0 | 0 | 0 |
| payment_failure | 0 | 0 | 0 | 30 | 0 | 0 |
| refund_status | 0 | 0 | 0 | 0 | 30 | 0 |
| wrong_or_missing_item | 0 | 0 | 0 | 0 | 0 | 30 |

Train accuracy 0.9792. TODO: two sentences on overfitting, and why these regularisers.
