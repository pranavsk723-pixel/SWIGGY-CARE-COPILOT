| category | precision | recall | F1 |
|---|---|---|---|
| app_or_account | 0.9032 | 0.9333 | 0.9180 |
| food_quality | 1.0000 | 0.9333 | 0.9655 |
| late_delivery | 0.9355 | 0.9667 | 0.9508 |
| payment_failure | 0.9375 | 1.0000 | 0.9677 |
| refund_status | 1.0000 | 0.9000 | 0.9474 |
| wrong_or_missing_item | 0.9355 | 0.9667 | 0.9508 |

Macro-F1: 0.9500

| true \ predicted | app_or_account | food_quality | late_delivery | payment_failure | refund_status | wrong_or_missing_item |
|---|---|---|---|---|---|---|
| app_or_account | 28 | 0 | 1 | 1 | 0 | 0 |
| food_quality | 1 | 28 | 0 | 0 | 0 | 1 |
| late_delivery | 1 | 0 | 29 | 0 | 0 | 0 |
| payment_failure | 0 | 0 | 0 | 30 | 0 | 0 |
| refund_status | 1 | 0 | 0 | 1 | 27 | 1 |
| wrong_or_missing_item | 0 | 0 | 1 | 0 | 0 | 29 |
