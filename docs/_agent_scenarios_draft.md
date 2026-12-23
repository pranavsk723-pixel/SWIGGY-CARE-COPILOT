| # | message | tools | INR | matches |
|---|---|---|---|---|
| 1 | ORD000266 was delivered so late, what do I get? | get_order_details, check_delay_compensation, predict_refund_risk | 100 | yes |
| 2 | Order ORD000047 arrived late | get_order_details, check_delay_compensation, predict_refund_risk | 50 | yes |
| 3 | ORD000009 reached after a long wait | get_order_details, check_delay_compensation, predict_refund_risk | 50 | yes |
| 4 | ORD000001 was a bit late | get_order_details, check_delay_compensation, predict_refund_risk | 0 | yes |
| 5 | ORD000002 was fine, just checking the status | get_order_details, check_delay_compensation, predict_refund_risk | 0 | yes |
| 6 | ORD999999 never reached me | get_order_details | - | yes |
| 7 | Where is ORD00026? | none | - | yes |
| 8 | How long does a card refund take? | search_policy | - | yes |

| invalid input | answer |
|---|---|
| 'Where is ORD00026?' | Sorry, ORD00026 is not a valid order ID. It should be ORD followed by six digits. |
| '   ' | Sorry, I received an empty message. Could you tell me how I can help? |
| 'ORD999999 never reached me' | Sorry, I could not find order ORD999999. Please check the ID and try again. |
