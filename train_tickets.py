import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from src.text import preprocess
from src.ticket_eval import split, report
from src.report import MODELS, emit

tr, te = split()
model = make_pipeline(TfidfVectorizer(analyzer=preprocess),
                      LogisticRegression(max_iter=3000, random_state=42))
model.fit(tr.ticket_text, tr.category)
joblib.dump(model, MODELS / "ticket_tfidf_v1.pkl")
emit("tickets_tfidf", *report(te.category, model.predict(te.ticket_text)))