# Data audit

Raw shape: (4080, 21). Fully duplicated rows: 80.

| column | dtype | missing |
|---|---|---|
| order_id | str | 0 |
| customer_id | str | 0 |
| order_date | str | 0 |
| order_hour | int64 | 0 |
| city | str | 0 |
| city_tier | str | 0 |
| cuisine_category | str | 0 |
| membership_level | str | 0 |
| payment_mode | str | 0 |
| weather | str | 0 |
| items_count | int64 | 0 |
| order_value_inr | int64 | 0 |
| delivery_distance_km | float64 | 0 |
| promised_eta_min | int64 | 0 |
| actual_delivery_min | int64 | 0 |
| restaurant_rating | float64 | 169 |
| customer_age | float64 | 195 |
| customer_tenure_days | int64 | 0 |
| orders_last_90d | int64 | 0 |
| avg_order_value_inr | int64 | 0 |
| refund_requested | int64 | 0 |

| statistic | order_hour | items_count | order_value_inr | delivery_distance_km | promised_eta_min | actual_delivery_min | restaurant_rating | customer_age | customer_tenure_days | orders_last_90d | avg_order_value_inr | refund_requested |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 4080.0000 | 4080.0000 | 4080.0000 | 4080.0000 | 4080.0000 | 4080.0000 | 3911.0000 | 3885.0000 | 4080.0000 | 4080.0000 | 4080.0000 | 4080.0000 |
| mean | 17.2830 | 3.5890 | 397.3440 | 4.1320 | 36.5120 | 50.9580 | 4.0840 | 40.7980 | 557.5740 | 10.9130 | 370.7200 | 0.1070 |
| std | 3.7800 | 1.5840 | 370.4000 | 2.3690 | 9.9170 | 18.8400 | 0.4920 | 13.8890 | 293.4220 | 5.7750 | 184.1740 | 0.3090 |
| min | 10.0000 | 1.0000 | 95.0000 | 0.4000 | 15.0000 | 13.0000 | 2.5000 | 18.0000 | 3.0000 | 1.0000 | 156.0000 | 0.0000 |
| 25% | 14.0000 | 2.0000 | 244.7500 | 2.4000 | 29.0000 | 39.0000 | 3.7000 | 28.0000 | 417.7500 | 5.0000 | 262.0000 | 0.0000 |
| 50% | 18.0000 | 3.0000 | 312.0000 | 3.7000 | 35.0000 | 49.0000 | 4.1000 | 41.0000 | 588.0000 | 13.0000 | 298.5000 | 0.0000 |
| 75% | 20.0000 | 5.0000 | 430.0000 | 5.4000 | 42.0000 | 59.0000 | 4.4000 | 53.0000 | 755.0000 | 15.0000 | 355.0000 | 0.0000 |
| max | 23.0000 | 9.0000 | 8874.0000 | 14.0000 | 80.0000 | 290.0000 | 5.0000 | 65.0000 | 1309.0000 | 22.0000 | 963.0000 | 1.0000 |
