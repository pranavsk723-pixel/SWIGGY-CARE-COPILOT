| query | gold | top-1 score | result |
|---|---|---|---|
| My food reached after an hour, do I get anything for the wait? | P01 | 0.4460 | [P04] |
| How long until the money is back in my bank account after cancelling? | P02 | 0.5340 | [P02] |
| They forgot to include my raita | P03 | 0.3080 | [P03] |
| The biryani was stone cold and soggy when it arrived | P04 | 0.2763 | [P04] |
| Amount debited from my UPI but the order did not go through | P05 | 0.5190 | [P05] |
| Can I pay by cash for a 3000 rupee order? | P06 | 0.5507 | [P06] |
| I changed my mind right after placing the order, any charge? | P07 | 0.4088 | [P07] |
| Can I use two coupons together? | P08 | 0.4246 | [P08] |
| I got a new SIM and need to update my registered number | P09 | 0.4905 | [P09] |
| The app freezes whenever I open the cart | P10 | 0.5306 | [P10] |
| Do Gold members pay delivery fee on small orders? | P11 | 0.6623 | [P11] |
| Nobody solved my issue for three days, who do I talk to? | P12 | 0.3322 | [P03] |
| What is the capital of Australia? | - | 0.0207 | No policy found for this question. |
| Recommend a good laptop under 60000 rupees | - | 0.1381 | No policy found for this question. |
| How do I invest in mutual funds? | - | 0.0462 | No policy found for this question. |

MIN_SCORE = 0.2072: just above the highest out-of-scope score (0.1381). Correct: 10/12. Refused out of scope: 3/3. In-scope wrongly refused: 0.

TODO: note that the threshold was chosen on these same questions; 6-10 lines on RAG vs fine-tuning.
