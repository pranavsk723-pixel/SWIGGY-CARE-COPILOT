Solver: saga, C=0.1 for both.

| penalty | zero coefficients | features removed |
|---|---|---|
| l2 | 0 | none |
| l1 | 24 | order_value_inr, delivery_distance_km, promised_eta_min, customer_age, customer_tenure_days, is_high_value_order, order_month, order_dayofweek, is_weekend, delay_ratio, value_per_item, membership_level_code, city_tier_Metro, city_tier_Tier-2, cuisine_category_North Indian, cuisine_category_South Indian, payment_mode_Card, payment_mode_Cash on Delivery, payment_mode_Wallet, weather_Clear, weather_Rain, segment_0, segment_1, segment_2 |

Random forest OOB score: 0.9044

| feature | impurity importance | permutation mean | permutation std |
|---|---|---|---|
| delay_ratio | 0.1097 | 0.0413 | 0.0149 |
| delay_min | 0.1096 | 0.0355 | 0.0156 |
| actual_delivery_min | 0.0868 | 0.0142 | 0.0121 |
| delivery_distance_km | 0.0586 | 0.0011 | 0.0073 |
| value_per_item | 0.0564 | -0.0056 | 0.0072 |
| restaurant_rating | 0.0545 | 0.0160 | 0.0086 |
| customer_tenure_days | 0.0536 | 0.0017 | 0.0054 |
| order_value_inr | 0.0533 | -0.0038 | 0.0092 |
| avg_order_value_inr | 0.0509 | 0.0001 | 0.0096 |
| promised_eta_min | 0.0467 | -0.0056 | 0.0087 |
