### Swiggy Care Copilot



\## Overview

A care-support system for a food-delivery service. It predicts refund risk for orders, routes ticket text to one of six categories, answers policy questions from a 12-policy handbook, and combines these in an agent with memory, served through a local FastAPI app. All data is synthetic; it is not Swiggy's real data.



\## Setup

Python 3.12 was used.



&#x20;   python -m venv .venv

&#x20;   # Windows: .venv\\Scripts\\activate    macOS/Linux: source .venv/bin/activate

&#x20;   python -m pip install -r requirements.txt



The first run downloads the `all-MiniLM-L6-v2` model and the NLTK WordNet data. No API key or paid service is needed.



\## How to reproduce

Run from the repository root, in this order. Later steps need files made by earlier ones.



Data:



&#x20;   python src/generate\_data.py



Part A (audit, exploration, cleaning, features):



&#x20;   python make\_audit.py

&#x20;   python make\_eda.py

&#x20;   python make\_clean.py

&#x20;   python make\_features.py



Part B (segments and refund-risk model):



&#x20;   python explore\_k.py

&#x20;   python make\_segments.py

&#x20;   python run\_baseline.py

&#x20;   python run\_ensembles.py

&#x20;   python run\_confusions.py

&#x20;   python run\_tuning.py

&#x20;   python run\_threshold.py

&#x20;   python run\_interpret.py

&#x20;   python run\_fairness.py

&#x20;   python check\_predict.py



Part C (ticket classification):



&#x20;   python make\_text\_report.py

&#x20;   python make\_tfidf\_report.py

&#x20;   python train\_tickets.py

&#x20;   python train\_mlp.py

&#x20;   python compare\_tickets.py



Part D (policy retrieval and RAG):



&#x20;   python make\_rag\_chunks.py

&#x20;   python make\_rag\_embed.py

&#x20;   python make\_rag\_store.py

&#x20;   python evaluate\_retrieval.py

&#x20;   python make\_llm\_demo.py

&#x20;   python check\_hallucination.py



Part E (care agent):



&#x20;   python check\_tools.py

&#x20;   python check\_agent.py

&#x20;   python run\_session.py



Part F (API). Start the server in one terminal:



&#x20;   python -m uvicorn app:app --port 8000



In a second terminal, run `python make\_api\_log.py`. Stop the server with Ctrl+C, then run:



&#x20;   python time\_predictions.py



Optional checks: `python test\_audit.py` and `python check\_memory.py`.



The reports in `docs/` include hand-written explanations. `make\_eda.py` and `make\_api\_log.py` overwrite their reports.



\## Repository layout



&#x20;   app.py            FastAPI app (Part F)

&#x20;   requirements.txt  pinned libraries

&#x20;   data/raw/         generated files (never edited)

&#x20;   data/processed/   cleaned data, features, segments, policy chunks, risk scores

&#x20;   src/              reusable code

&#x20;   models/           saved models and model\_registry.md

&#x20;   prompts/          system\_prompt.md

&#x20;   docs/             reports

&#x20;   notebooks/        optional exploration (not graded)



Scripts in the root folder each run one task and print or save its output.



\## Versions used

numpy==2.5.5

pandas==3.1.2

scikit-learn==1.10.0

joblib==1.6.0

XGBoost==3.5.0

nltk==3.10.4

torch==2.16.0

sentence transformers==6.3.0

Fast API==0.168.4

uvicorn==0.58.0

pydantic==2.14.4



\## Results summary



| item | result |

|---|---|

| Champion refund-risk model | tuned XGBoost (model\_v2), chosen by cross-validated average precision |

| CV average precision | 0.4161 |

| Test ROC AUC | 0.7871 |

| Test precision / recall / F1 at threshold 0.5 | 0.8500 / 0.2000 / 0.3238 |

| Test precision / recall / F1 at RISK\_THRESHOLD 0.2 | 0.3519 / 0.4471 / 0.3938 |

| Test-set cost at threshold 0.2 | INR 6,690 |

| TF-IDF + logistic regression macro-F1 | 0.9500 |

| Embeddings + PyTorch MLP macro-F1 | 0.9833 |

| Semantic retrieval, section chunks (hit@1 / hit@3) | 10/12 (83.3%) / 11/12 (91.7%) |

| Semantic retrieval, fixed chunks (hit@1 / hit@3) | 10/12 (83.3%) / 11/12 (91.7%) |

| Keyword baseline (hit@1 / hit@3) | 5/12 (41.7%) / 8/12 (66.7%) |



The untuned logistic regression baseline scored a higher test ROC AUC (0.7901) than the champion. The champion was not changed, because models are not chosen using test scores.



\## Model card



\*\*Intended use.\*\* Flag orders that may lead to a refund request, so that a care agent can check them. It must not be used to refuse refunds or penalise customers.



\*\*Data.\*\* 4,000 unique synthetic orders (10.675% with a refund request), split 80/20 with stratification.



\*\*Metrics.\*\* See Results summary. At threshold 0.2 the model still misses more than half of refund requests (recall 0.4471).



\*\*Fairness (test set, threshold 0.2).\*\*



| group | orders | positives | flagged share | recall | precision |

|---|---|---|---|---|---|

| Metro | 634 | 67 | 0.1199 | 0.4328 | 0.3816 |

| Tier-2 | 166 | 18 | 0.1928 | 0.5000 | 0.2812 |



Tier-2 orders are flagged more often and with lower precision. A separate Tier-2 threshold, chosen on training data, is a possible mitigation. With only 18 Tier-2 positives, these gaps are indicative only.



\*\*Known limitations.\*\*

\- The data is synthetic, so results may not hold for real orders.

\- Actual delivery time is known only after delivery, so the model scores delivered orders.

\- The threshold was chosen on the test set, as was the retrieval MIN\_SCORE on its 15 test questions.

\- Cleaning and segmentation statistics use all rows.

\- Random forest and XGBoost with default settings overfit strongly (train AUC 1.0).



\*\*Human oversight.\*\* A care agent reviews every flagged order before any action. Refund refusals and escalations are always decided by a person.



\## Monitoring and retraining



| signal | trigger to retrain or review |

|---|---|

| Monthly refund rate | moves more than 3 percentage points from 10.675% |

| Median delivery delay | moves more than 5 minutes from the training value |

| Ticket category mix | any category share moves more than 10 percentage points |

| Recall on reviewed orders | falls below 0.35 |



\## Versioning

Git holds the code, prompts, reports and requirements. Data and trained models would be better held in a data-and-model version control system such as DVC, with a small pointer file in Git. They are committed here because the submission needs them in one repository. Code alone cannot reproduce a model, because the result also depends on the exact training data, library versions and random seeds.



\## Responsible AI checklist



| item | status | evidence or reason |

|---|---|---|

| Data representativeness | not met | the data is synthetic, not real customer data |

| Missing data and outliers handled | met | docs/data\_audit.md |

| Bias evaluated on all groups | not met | only city tier was checked |

| Stability under cross-validation | met | docs/modelling\_report.md, Task 4 |

| Explainability | met | docs/modelling\_report.md, Task 7 |

| Privacy | met | synthetic data only; no real customer information |

| Human oversight for high-risk decisions | not met | the rule is stated in the Model card but not enforced in code |

| Continuous monitoring | not met | signals are planned but no monitoring runs |





