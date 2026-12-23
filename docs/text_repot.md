### Part-C



#### Task-1



| original | cleaned |

|---|---|

| I was promised a refund but nothing has come back to my account, very disappointed!!! | i was promised a refund but nothing has come back to my account very disappointed |

| GOT PANEER INSTEAD OF CHICKEN, WRONG ITEM DELIVERED, THIS IS URGENT | got paneer instead of chicken wrong item delivered this is urgent |

| CARD WAS CHARGED AND THE APP SAYS PAYMENT PENDING, THIS IS URGENT | card was charged and the app says payment pending this is urgent |

| incomplete order delivered, the raita is absent https://help.example.com/t/6474 | incomplete order delivered the raita is absent |

| order delayed by almost an hour, nobody is updating me, thanks | order delayed by almost an hour nobody is updating me thanks |



| word | Porter stem | WordNet lemma (verb) |

|---|---|---|

| already | alreadi | already |

| application | applic | application |

| are | are | be |



Stemming: I chose Porter stemming because it is fast and groups word forms such as "delayed" and "delay", which is enough for routing.



| category | tickets |

|---|---|

| refund\_status | 150 |

| wrong\_or\_missing\_item | 150 |

| payment\_failure | 150 |

| late\_delivery | 150 |

| app\_or\_account | 150 |

| food\_quality | 150 |



#### Task-2 and Task-3



| matrix | vocabulary | shape | % zeros |

|---|---|---|---|

| Bag of Words | 170 | (900, 170) | 96.1255 |

| TF-IDF | 170 | (900, 170) | 96.1255 |



Ticket index 0: I was promised a refund but nothing has come back to my account, very disappointed!!!



Tokens: \['promis', 'refund', 'come', 'account', 'disappoint']



TF = 1/5 = 0.200000



IDF = ln(900/129) = 1.942582



TF x IDF = 0.388516; function returns 0.388516



| term | score |

|---|---|

| come | 0.7167 |

| promis | 0.5627 |

| account | 0.5225 |

| disappoint | 0.5079 |

| refund | 0.3885 |



#### Task-4



| category | precision | recall | F1 |

|---|---|---|---|

| app\_or\_account | 0.9032 | 0.9333 | 0.9180 |

| food\_quality | 1.0000 | 0.9333 | 0.9655 |

| late\_delivery | 0.9355 | 0.9667 | 0.9508 |

| payment\_failure | 0.9375 | 1.0000 | 0.9677 |

| refund\_status | 1.0000 | 0.9000 | 0.9474 |

| wrong\_or\_missing\_item | 0.9355 | 0.9667 | 0.9508 |



Macro-F1: 0.9500



| true \\ predicted | app\_or\_account | food\_quality | late\_delivery | payment\_failure | refund\_status | wrong\_or\_missing\_item |

|---|---|---|---|---|---|---|

| app\_or\_account | 28 | 0 | 1 | 1 | 0 | 0 |

| food\_quality | 1 | 28 | 0 | 0 | 0 | 1 |

| late\_delivery | 1 | 0 | 29 | 0 | 0 | 0 |

| payment\_failure | 0 | 0 | 0 | 30 | 0 | 0 |

| refund\_status | 1 | 0 | 0 | 1 | 27 | 1 |

| wrong\_or\_missing\_item | 0 | 0 | 1 | 0 | 0 | 29 |



#### Task-5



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

| app\_or\_account | 0.9375 | 1.0000 | 0.9677 |

| food\_quality | 1.0000 | 0.9333 | 0.9655 |

| late\_delivery | 1.0000 | 0.9667 | 0.9831 |

| payment\_failure | 1.0000 | 1.0000 | 1.0000 |

| refund\_status | 0.9677 | 1.0000 | 0.9836 |

| wrong\_or\_missing\_item | 1.0000 | 1.0000 | 1.0000 |



Macro-F1: 0.9833



| true \\ predicted | app\_or\_account | food\_quality | late\_delivery | payment\_failure | refund\_status | wrong\_or\_missing\_item |

|---|---|---|---|---|---|---|

| app\_or\_account | 30 | 0 | 0 | 0 | 0 | 0 |

| food\_quality | 1 | 28 | 0 | 0 | 1 | 0 |

| late\_delivery | 1 | 0 | 29 | 0 | 0 | 0 |

| payment\_failure | 0 | 0 | 0 | 30 | 0 | 0 |

| refund\_status | 0 | 0 | 0 | 0 | 30 | 0 |

| wrong\_or\_missing\_item | 0 | 0 | 0 | 0 | 0 | 30 |



Train accuracy 0.9792. 

The training loss fell steadily from 1.6905 at epoch 10 to 0.1183 at epoch 150, and train accuracy (0.9792) is slightly below test accuracy (0.9833, 177 of 180 correct), so there is no sign of overfitting. I used dropout (0.3) to stop the network relying too heavily on particular embedding features and weight decay (1e-4) to keep the weights small, because there are only 720 training tickets.



#### Task-6



| score | TF-IDF | MLP |

|---|---|---|

| macro-F1 | 0.9500 | 0.9833 |

| app\_or\_account | 0.9180 | 0.9677 |

| food\_quality | 0.9655 | 0.9655 |

| late\_delivery | 0.9508 | 0.9831 |

| payment\_failure | 0.9677 | 1.0000 |

| refund\_status | 0.9474 | 0.9836 |

| wrong\_or\_missing\_item | 0.9508 | 1.0000 |



| classifier | ticket | true | predicted | likely cause |

|---|---|---|---|---|

| mlp | food quality was terrible, soggy and undercooked, also unable to update my delivery address in the application, kindly resolve | food\_quality | app\_or\_account | Second complaint: the long address-update clause pulled it to app\_or\_account |

| mlp | The food was cold and tasted stale when it arrived, also i was promised a refund but nothing has come back to my account, this is urgent!!! | food\_quality | refund\_status | Second complaint: the clear refund wording outweighed the food complaint |

| mlp | the delivery partner is taking forever and the tracker is stuck, also the promo code field does not load and the screen goes blank | late\_delivery | app\_or\_account | Second complaint: promo code and blank screen are strong app signals |

| tfidf | Cancelled my order last week and the money has not returned, also they packed the wrong item and forgot the extra side, this is urgent!!! | refund\_status | wrong\_or\_missing\_item | Second complaint: "wrong item" and "extra side" outweighed the refund wording |

| tfidf | refund shows processed but I have not received it in my bank, also transaction declined error but balance reduced, thanks | refund\_status | payment\_failure | Vocabulary overlap: bank, transaction and balance are also payment-failure words |

| tfidf | cancelled my order last week and the money has not returned, also the app crashes every time I open the cart, thanks order #ORD000755 @support #worstservice | refund\_status | app\_or\_account | Second complaint: "app crashes" and "cart" are strong app words |

| tfidf | MY COLD COFFEE WAS NOT IN THE PACKAGE AT ALL, ALSO THE DELIVERY PARTNER IS TAKING FOREVER AND THE TRACKER IS STUCK order #ORD000288 @support #worstservice | wrong\_or\_missing\_item | late\_delivery | Second complaint: the delivery delay clause outweighed the missing item |

| tfidf | FOUND A HAIR IN MY BUTTER NAAN, THIS IS UNHYGIENIC, ALSO THE APP CRASHES EVERY TIME I OPEN THE CART | food\_quality | app\_or\_account | Second complaint: "app crashes" and "cart" outweighed the hygiene complaint |

| tfidf | kyc verification is stuck and I cannot continue, also the delivery partner is taking forever and the tracker is stuck | app\_or\_account | late\_delivery | Second complaint, and "stuck" appears in both the account and delivery clauses |

| tfidf | the masala dosa was spilled everywhere and the packing was leaking, also the item I paid for is missing in the delivery order #ORD001101 | food\_quality | wrong\_or\_missing\_item | Second complaint: "missing" strongly suggests wrong\_or\_missing\_item |

| tfidf | unable to update my delivery address in the application, also the wallet payment did not go through yet money is gone order #ORD001761 | app\_or\_account | payment\_failure | Second complaint: wallet, payment and money are strong payment words |



I choose the MLP for routing in Parts E and F because its macro-F1 is 0.9833 against 0.9500 for TF-IDF, and its per-class F1 is higher in five categories and tied on food\_quality (0.9655). This choice was made on the test set, so the reported score may be slightly optimistic.

