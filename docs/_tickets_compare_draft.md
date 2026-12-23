| score | TF-IDF | MLP |
|---|---|---|
| macro-F1 | 0.9500 | 0.9833 |
| app_or_account | 0.9180 | 0.9677 |
| food_quality | 0.9655 | 0.9655 |
| late_delivery | 0.9508 | 0.9831 |
| payment_failure | 0.9677 | 1.0000 |
| refund_status | 0.9474 | 0.9836 |
| wrong_or_missing_item | 0.9508 | 1.0000 |

| classifier | ticket | true | predicted | likely cause |
|---|---|---|---|---|
| mlp | food quality was terrible, soggy and undercooked, also unable to update my delivery address in the application, kindly resolve | food_quality | app_or_account | TODO cause |
| mlp | The food was cold and tasted stale when it arrived, also i was promised a refund but nothing has come back to my account, this is urgent!!! | food_quality | refund_status | TODO cause |
| mlp | the delivery partner is taking forever and the tracker is stuck, also the promo code field does not load and the screen goes blank | late_delivery | app_or_account | TODO cause |
| tfidf | Cancelled my order last week and the money has not returned, also they packed the wrong item and forgot the extra side, this is urgent!!! | refund_status | wrong_or_missing_item | TODO cause |
| tfidf | refund shows processed but I have not received it in my bank, also transaction declined error but balance reduced, thanks | refund_status | payment_failure | TODO cause |
| tfidf | cancelled my order last week and the money has not returned, also the app crashes every time I open the cart, thanks order #ORD000755 @support #worstservice | refund_status | app_or_account | TODO cause |
| tfidf | MY COLD COFFEE WAS NOT IN THE PACKAGE AT ALL, ALSO THE DELIVERY PARTNER IS TAKING FOREVER AND THE TRACKER IS STUCK order #ORD000288 @support #worstservice | wrong_or_missing_item | late_delivery | TODO cause |
| tfidf | FOUND A HAIR IN MY BUTTER NAAN, THIS IS UNHYGIENIC, ALSO THE APP CRASHES EVERY TIME I OPEN THE CART | food_quality | app_or_account | TODO cause |
| tfidf | kyc verification is stuck and I cannot continue, also the delivery partner is taking forever and the tracker is stuck | app_or_account | late_delivery | TODO cause |
| tfidf | the masala dosa was spilled everywhere and the packing was leaking, also the item I paid for is missing in the delivery order #ORD001101 | food_quality | wrong_or_missing_item | TODO cause |
| tfidf | unable to update my delivery address in the application, also the wallet payment did not go through yet money is gone order #ORD001761 | app_or_account | payment_failure | TODO cause |

TODO: which classifier you choose and why (set CHOSEN in src/text.py).
