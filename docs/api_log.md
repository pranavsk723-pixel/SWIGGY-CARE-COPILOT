## Part-F:


#### Task-1,2: 



\# API log



Start command: `python -m uvicorn app:app --port 8000`



\### POST /predict-risk (200, 49.5 ms)



Request:

```json

{"order\_id": "ORD001627", "customer\_id": "C0878", "order\_date": "2026-03-16", "order\_hour": 22, "city": "Mumbai", "city\_tier": "Metro", "cuisine\_category": "Biryani", "membership\_level": "Silver", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 864, "delivery\_distance\_km": 3.0, "promised\_eta\_min": 33, "actual\_delivery\_min": 57, "restaurant\_rating": 3.4, "customer\_age": 29.0, "customer\_tenure\_days": 654, "orders\_last\_90d": 4, "avg\_order\_value\_inr": 766, "is\_high\_value\_order": true}

```

Response:

```json

{"risk\_probability":0.2788647711277008,"threshold":0.2,"flag":true}

```



\### POST /predict-risk (200, 32.2 ms)



Request:

```json

{"order\_id": "ORD001259", "customer\_id": "C0788", "order\_date": "2026-06-17", "order\_hour": 14, "city": "Jaipur", "city\_tier": "Tier-2", "cuisine\_category": "North Indian", "membership\_level": "Gold", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 276, "delivery\_distance\_km": 6.5, "promised\_eta\_min": 44, "actual\_delivery\_min": 55, "restaurant\_rating": 4.1, "customer\_age": 21.0, "customer\_tenure\_days": 633, "orders\_last\_90d": 21, "avg\_order\_value\_inr": 337, "is\_high\_value\_order": false}

```

Response:

```json

{"risk\_probability":0.030090108513832092,"threshold":0.2,"flag":false}

```



\### POST /predict-risk (422, 13.0 ms)



Request:

```json

{"order\_id": "ORD001627", "customer\_id": "C0878", "order\_date": "2026-03-16", "order\_hour": 99, "city": "Mumbai", "city\_tier": "Metro", "cuisine\_category": "Biryani", "membership\_level": "Silver", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 864, "delivery\_distance\_km": 3.0, "promised\_eta\_min": 33, "actual\_delivery\_min": 57, "restaurant\_rating": 3.4, "customer\_age": 29.0, "customer\_tenure\_days": 654, "orders\_last\_90d": 4, "avg\_order\_value\_inr": 766, "is\_high\_value\_order": true}

```

Response:

```json

{"detail":\[{"type":"less\_than\_equal","loc":\["body","order\_hour"],"msg":"Input should be less than or equal to 23","input":99,"ctx":{"le":23}}]}

```



\### POST /triage (200, 17.8 ms)



Request:

```json

{"text": "my order is very late"}

```

Response:

```json

{"category":"late\_delivery","confidence":0.44126144075021917}

```



\### POST /triage (200, 5.4 ms)



Request:

```json

{"text": "money debited but no order"}

```

Response:

```json

{"category":"payment\_failure","confidence":0.6344305208053206}

```



\### POST /triage (422, 23.4 ms)



Request:

```json

{"text": "   "}

```

Response:

```json

{"detail":\[{"type":"string\_pattern\_mismatch","loc":\["body","text"],"msg":"String should match pattern '\\\\S'","input":"   ","ctx":{"pattern":"\\\\S"}}]}

```



\### POST /ask (200, 61.3 ms)



Request:

```json

{"message": "ORD000266 was late", "session\_id": "a"}

```

Response:

```json

{"answer":"Order ORD000266 had a delay of 104 minutes. Compensation due is INR 100. \[P01]","trace":\[{"thought":"Class late\_delivery; order ID known, fetch it.","action":"get\_order\_details","action\_input":"ORD000266","observation":{"order\_id":"ORD000266","city":"Bengaluru","payment\_mode":"UPI","promised\_eta\_min":30,"actual\_delivery\_min":134,"order\_value\_inr":406,"membership\_level":"Gold","delay\_min":104}},{"thought":"Apply the delay policy.","action":"check\_delay\_compensation","action\_input":"ORD000266","observation":{"delay\_min":104,"compensation\_inr":100,"policy\_id":"P01"}},{"thought":"Check refund risk for internal follow-up.","action":"predict\_refund\_risk","action\_input":"ORD000266","observation":{"risk\_probability":0.8234021067619324,"flag":true}}]}

```



\### POST /ask (200, 49.6 ms)



Request:

```json

{"message": "How long does a card refund take?", "session\_id": "a"}

```

Response:

```json

{"answer":"Refund Timelines Approved refunds go back to the original payment method. Wallet refunds are instant, UPI refunds take 2 to 3 business days, and card refunds take 5 to 7 business days. Refund timelines start when the refund is approved, not when the order was placed. \[P02]","trace":\[{"thought":"Class refund\_status; policy question.","action":"search\_policy","action\_input":"How long does a card refund take?","observation":{"results":\[{"id":"P02","text":"## P02 - Refund Timelines\\nApproved refunds go back to the original payment method. Wallet refunds are instant, UPI refunds take 2 to 3 business days, and card refunds take 5 to 7 business days. Refund timelines start when the refund is approved, not when the order was placed.","score":0.722183346644193},{"id":"P01","text":"## P01 - Late Delivery Compensation\\nWhen an order arrives 30 minutes or more after the promised ETA, the customer receives a 50 INR wallet credit. When it arrives 60 minutes or more after the promised ETA, the credit is 100 INR. Credits are added automatically within 24 hours and do not need a request.","score":0.37895634763410324},{"id":"P05","text":"## P05 - Failed Payments with Amount Deducted\\nIf money is deducted but the order is not confirmed, the amount is reversed automatically within 48 hours. If the reversal has not appeared after 48 hours, the customer should contact care with the transaction reference.","score":0.3723878623820049}]}}]}

```



\### POST /ask (422, 2.8 ms)



Request:

```json

{"message": "hello"}

```

Response:

```json

{"detail":\[{"type":"missing","loc":\["body","session\_id"],"msg":"Field required","input":{"message":"hello"}}]}

```



## Part-F:





#### Task-1,2: 



\# API log



Start command: `python -m uvicorn app:app --port 8000`



\### POST /predict-risk (200, 49.5 ms)



Request:

```json

{"order\_id": "ORD001627", "customer\_id": "C0878", "order\_date": "2026-03-16", "order\_hour": 22, "city": "Mumbai", "city\_tier": "Metro", "cuisine\_category": "Biryani", "membership\_level": "Silver", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 864, "delivery\_distance\_km": 3.0, "promised\_eta\_min": 33, "actual\_delivery\_min": 57, "restaurant\_rating": 3.4, "customer\_age": 29.0, "customer\_tenure\_days": 654, "orders\_last\_90d": 4, "avg\_order\_value\_inr": 766, "is\_high\_value\_order": true}

```

Response:

```json

{"risk\_probability":0.2788647711277008,"threshold":0.2,"flag":true}

```



\### POST /predict-risk (200, 32.2 ms)



Request:

```json

{"order\_id": "ORD001259", "customer\_id": "C0788", "order\_date": "2026-06-17", "order\_hour": 14, "city": "Jaipur", "city\_tier": "Tier-2", "cuisine\_category": "North Indian", "membership\_level": "Gold", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 276, "delivery\_distance\_km": 6.5, "promised\_eta\_min": 44, "actual\_delivery\_min": 55, "restaurant\_rating": 4.1, "customer\_age": 21.0, "customer\_tenure\_days": 633, "orders\_last\_90d": 21, "avg\_order\_value\_inr": 337, "is\_high\_value\_order": false}

```

Response:

```json

{"risk\_probability":0.030090108513832092,"threshold":0.2,"flag":false}

```



\### POST /predict-risk (422, 13.0 ms)



Request:

```json

{"order\_id": "ORD001627", "customer\_id": "C0878", "order\_date": "2026-03-16", "order\_hour": 99, "city": "Mumbai", "city\_tier": "Metro", "cuisine\_category": "Biryani", "membership\_level": "Silver", "payment\_mode": "UPI", "weather": "Clear", "items\_count": 4, "order\_value\_inr": 864, "delivery\_distance\_km": 3.0, "promised\_eta\_min": 33, "actual\_delivery\_min": 57, "restaurant\_rating": 3.4, "customer\_age": 29.0, "customer\_tenure\_days": 654, "orders\_last\_90d": 4, "avg\_order\_value\_inr": 766, "is\_high\_value\_order": true}

```

Response:

```json

{"detail":\[{"type":"less\_than\_equal","loc":\["body","order\_hour"],"msg":"Input should be less than or equal to 23","input":99,"ctx":{"le":23}}]}

```



\### POST /triage (200, 17.8 ms)



Request:

```json

{"text": "my order is very late"}

```

Response:

```json

{"category":"late\_delivery","confidence":0.44126144075021917}

```



\### POST /triage (200, 5.4 ms)



Request:

```json

{"text": "money debited but no order"}

```

Response:

```json

{"category":"payment\_failure","confidence":0.6344305208053206}

```



\### POST /triage (422, 23.4 ms)



Request:

```json

{"text": "   "}

```

Response:

```json

{"detail":\[{"type":"string\_pattern\_mismatch","loc":\["body","text"],"msg":"String should match pattern '\\\\S'","input":"   ","ctx":{"pattern":"\\\\S"}}]}

```



\### POST /ask (200, 61.3 ms)



Request:

```json

{"message": "ORD000266 was late", "session\_id": "a"}

```

Response:

```json

{"answer":"Order ORD000266 had a delay of 104 minutes. Compensation due is INR 100. \[P01]","trace":\[{"thought":"Class late\_delivery; order ID known, fetch it.","action":"get\_order\_details","action\_input":"ORD000266","observation":{"order\_id":"ORD000266","city":"Bengaluru","payment\_mode":"UPI","promised\_eta\_min":30,"actual\_delivery\_min":134,"order\_value\_inr":406,"membership\_level":"Gold","delay\_min":104}},{"thought":"Apply the delay policy.","action":"check\_delay\_compensation","action\_input":"ORD000266","observation":{"delay\_min":104,"compensation\_inr":100,"policy\_id":"P01"}},{"thought":"Check refund risk for internal follow-up.","action":"predict\_refund\_risk","action\_input":"ORD000266","observation":{"risk\_probability":0.8234021067619324,"flag":true}}]}

```



\### POST /ask (200, 49.6 ms)



Request:

```json

{"message": "How long does a card refund take?", "session\_id": "a"}

```

Response:

```json

{"answer":"Refund Timelines Approved refunds go back to the original payment method. Wallet refunds are instant, UPI refunds take 2 to 3 business days, and card refunds take 5 to 7 business days. Refund timelines start when the refund is approved, not when the order was placed. \[P02]","trace":\[{"thought":"Class refund\_status; policy question.","action":"search\_policy","action\_input":"How long does a card refund take?","observation":{"results":\[{"id":"P02","text":"## P02 - Refund Timelines\\nApproved refunds go back to the original payment method. Wallet refunds are instant, UPI refunds take 2 to 3 business days, and card refunds take 5 to 7 business days. Refund timelines start when the refund is approved, not when the order was placed.","score":0.722183346644193},{"id":"P01","text":"## P01 - Late Delivery Compensation\\nWhen an order arrives 30 minutes or more after the promised ETA, the customer receives a 50 INR wallet credit. When it arrives 60 minutes or more after the promised ETA, the credit is 100 INR. Credits are added automatically within 24 hours and do not need a request.","score":0.37895634763410324},{"id":"P05","text":"## P05 - Failed Payments with Amount Deducted\\nIf money is deducted but the order is not confirmed, the amount is reversed automatically within 48 hours. If the reversal has not appeared after 48 hours, the customer should contact care with the transaction reference.","score":0.3723878623820049}]}}]}

```



\### POST /ask (422, 2.8 ms)



Request:

```json

{"message": "hello"}

```

Response:

```json

{"detail":\[{"type":"missing","loc":\["body","session\_id"],"msg":"Field required","input":{"message":"hello"}}]}

```



#### Task-3:





\## Batch versus real-time



| mode | orders | total ms | ms per order |

|---|---|---|---|

| real-time (average of 100) | 100 | 1089.5315 | 10.8953 |

| batch | 4000 | 90.8193 | 0.0227 |



Batch prediction took 0.0227 ms per order against 10.8953 ms in real-time mode, about 480 times faster per order, because it builds features and calls the model once for all rows.

Use batch for the nightly list of risky orders to check proactively, where all orders can be scored together.

Use real-time for a live chat message or a single new order, where the agent needs an answer immediately.

At about 11 ms per order, real-time scoring is still fast enough for live use.

