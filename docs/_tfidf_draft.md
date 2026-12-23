| matrix | vocabulary | shape | % zeros |
|---|---|---|---|
| Bag of Words | 170 | (900, 170) | 96.1255 |
| TF-IDF | 170 | (900, 170) | 96.1255 |

Ticket index 0: I was promised a refund but nothing has come back to my account, very disappointed!!!

Tokens: ['promis', 'refund', 'come', 'account', 'disappoint']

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
