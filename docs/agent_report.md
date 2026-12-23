### Part-E:



#### Task-1:



get\_order\_details ORD000266 {'order\_id': 'ORD000266', 'city': 'Bengaluru', 'payment\_mode': 'UPI', 'promised\_eta\_min': 30, 'actual\_delivery\_min': 134, 'order\_value\_inr': 406, 'membership\_level': 'Gold', 'delay\_min': 104}

get\_order\_details ORD999999 {'error': 'order not found'}

get\_order\_details ORD00026 {'error': 'malformed order ID'}

check\_delay\_compensation ORD000266 {'delay\_min': 104, 'compensation\_inr': 100, 'policy\_id': 'P01'}

check\_delay\_compensation ORD999999 {'error': 'order not found'}

check\_delay\_compensation ORD00026 {'error': 'malformed order ID'}

predict\_refund\_risk ORD000266 {'risk\_probability': 0.8234021067619324, 'flag': True}

predict\_refund\_risk ORD999999 {'error': 'order not found'}

predict\_refund\_risk ORD00026 {'error': 'malformed order ID'}

\['P02', 'P01', 'P05']



#### Task-2,3,6:





| # | message | tools | INR | matches |

|---|---|---|---|---|

| 1 | ORD000266 was delivered so late, what do I get? | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 100 | yes |

| 2 | Order ORD000047 arrived late | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 50 | yes |

| 3 | ORD000009 reached after a long wait | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 50 | yes |

| 4 | ORD000001 was a bit late | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 0 | yes |

| 5 | ORD000002 was fine, just checking the status | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 0 | yes |

| 6 | ORD999999 never reached me | get\_order\_details | - | yes |

| 7 | Where is ORD00026? | none | - | yes |

| 8 | How long does a card refund take? | search\_policy | - | yes |



| invalid input | answer |

|---|---|

| 'Where is ORD00026?' | Sorry, ORD00026 is not a valid order ID. It should be ORD followed by six digits. |

| '   ' | Sorry, I received an empty message. Could you tell me how I can help? |

| 'ORD999999 never reached me' | Sorry, I could not find order ORD999999. Please check the ID and try again. |





#### Task-4:



OK 150 1





#### Task-5:





| turn | user | answer | tools / memory | buffer tokens | dropped | recalled |

|---|---|---|---|---|---|---|

| 1 | Hi, I am Aarav from Pune. | Hello, I have noted this. Customer name: Aarav; city: Pune; last order: none. \[MEMORY] | key\_facts | 20 | no | - |

| 2 | My order ORD000266 was very late. | Order ORD000266 had a delay of 104 minutes. Compensation due is INR 100. \[P01] | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 40 | no | turn 1 (0.152) |

| 3 | Will I get any compensation for it? | Order ORD000266 had a delay of 104 minutes. Compensation due is INR 100. \[P01] | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk | 61 | no | turn 2 (0.113), turn 1 (0.045) |

| 4 | Also what is the refund timeline for UPI? | Refund Timelines Approved refunds go back to the original payment method. Wallet refunds are instant, UPI refunds take 2 to 3 business days, and card refunds take 5 to 7 business days. Refund timelines start when the refund is approved, not when the order was placed. \[P02] | search\_policy | 116 | no | turn 2 (0.271), turn 3 (0.218) |

| 5 | Can I use two promo codes next time? | Promo Codes and Discounts Only one promo code can be applied to an order. Expired or minimum-value-not-met codes are rejected at checkout. Discounts are not combinable with wallet cashback offers. \[P08] | search\_policy | 149 | yes | turn 2 (0.240), turn 3 (0.153) |

| 6 | How do I change my registered mobile number? | Account and Mobile Number Changes The registered mobile number can be changed from the account settings after verifying a one-time password sent to the existing number. Accounts locked after repeated failed sign-in attempts are unlocked after identity verification. \[P09] | search\_policy | 141 | yes | turn 5 (0.220), turn 2 (0.135) |

| 7 | Do Gold members get free delivery? | Gold Membership Benefits Gold members get free delivery on orders above 199 INR and priority handling of care tickets. Membership is granted to customers with 12 or more orders in the last 90 days. \[P11] | search\_policy | 127 | yes | turn 2 (0.192), turn 3 (0.188) |

| 8 | The app freezes on the cart page. | App Problems For crashes, freezing or blank screens, customers should update the app to the latest version and clear its cache. If the problem continues, care logs a technical ticket and shares the ticket number. \[P10] | search\_policy | 131 | yes | turn 2 (0.188), turn 7 (0.130) |

| 9 | What is the cancellation fee after the restaurant accepts? | Order Cancellation An order can be cancelled free of charge within 60 seconds of placing it. After the restaurant accepts the order, a cancellation fee equal to 50 percent of the order value applies. Once the order is picked up it cannot be cancelled. \[P07] | search\_policy | 138 | yes | turn 4 (0.324), turn 7 (0.307) |

| 10 | Is Cash on Delivery allowed for a 2500 rupee order? | Cash on Delivery Rules Cash on Delivery is available only for orders up to 2000 INR. Orders above 2000 INR must be paid online. Customers with repeated refused deliveries may lose the cash option. \[P06] | search\_policy | 142 | yes | turn 7 (0.420), turn 9 (0.230) |

| 11 | Remind me which order I complained about and what is my name? | Your name is Aarav and your order is ORD000266. \[MEMORY] | key\_facts | 121 | yes | turn 2 (0.492), turn 3 (0.188) |

| 12 | What did I ask earlier about changing my number? | In turn 6 you asked: How do I change my registered mobile number? \[MEMORY] | recall | 144 | yes | turn 6 (0.555), turn 11 (0.306) |



\### Rule table



| condition | action |

|---|---|

| Empty message or malformed order ID | Polite refusal, no tool |

| Memory question ("remind me", "what did I ask", "what is my name") | Vector recall for past questions, otherwise key facts |

| Order ID in the message, or lateness or compensation words with a remembered ID | get\_order\_details, check\_delay\_compensation, predict\_refund\_risk |

| Order ID not found | get\_order\_details only, then polite refusal |

| Introduction with no order ID | Store and confirm key facts |

| Any other message, or an order message that also mentions refund, cancel, promo, coupon, policy or timeline | search\_policy |



\### Memory behind turns 3, 11 and 12

\- Turn 3: key facts supplied the last order ID (ORD000266), giving a 104-minute delay and INR 100.

\- Turn 11: key facts supplied the name (Aarav) and order ID, after older turns had been dropped from the buffer view.

\- Turn 12: vector memory recalled turn 6 with a similarity of 0.555.



\### Single agent or several

I built a single agent because there are only four tools and a short, fixed set of rules.

One agent keeps all the memory in one place, with no handoffs.

It is also easier to test and trace.

I would split it if the tools and rules grew much larger, or if teams needed to update parts separately.

A triage agent would check input and classify it, then pass the message, category and order ID.

An order agent would look up the order, compensation and risk, then pass those facts on.

A policy agent would retrieve the policy and return an answer with its ID.

A response agent would combine these results with the session memory and reply to the customer.







