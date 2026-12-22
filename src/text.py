"""Part C: cleaning, TF-IDF, embeddings, routing."""
import math
import re
from functools import lru_cache
import joblib
import numpy as np
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from src.report import MODELS

LABELS = ["app_or_account", "food_quality", "late_delivery", "payment_failure",
          "refund_status", "wrong_or_missing_item"]
CHOSEN = "tfidf"  # change to "mlp" if compare_tickets.py shows it is better
_stem = PorterStemmer().stem

def _strip(s):
    s = s.lower()
    s = re.sub(r"(https?://|www\.)\S+", " ", s)
    s = re.sub(r"@\w+", " ", s)
    s = re.sub(r"\border\s*#?\s*ord\d+|#?\bord\d+", " ", s)
    return re.sub(r"#\w+", " ", s)

def clean_text(s):
    return re.sub(r"[^a-z\s]", " ", _strip(s)).split()

def preprocess(s):
    return [_stem(w) for w in clean_text(s) if w not in ENGLISH_STOP_WORDS]

def light_clean(s):
    return " ".join(_strip(s).split())

def tfidf_manual(corpus, doc_index, term):
    """corpus is a list of token lists."""
    doc = corpus[doc_index]
    df = sum(term in d for d in corpus)
    if not doc or not df:
        return 0.0
    return (doc.count(term) / len(doc)) * math.log(len(corpus) / df)

@lru_cache
def embedder():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

def embed(texts):
    X = np.asarray(embedder().encode(list(texts), show_progress_bar=False), dtype=np.float32)
    assert X.shape[1] == 384
    return X

def make_mlp():
    from torch import nn
    return nn.Sequential(nn.Linear(384, 128), nn.ReLU(), nn.Dropout(0.3), nn.Linear(128, len(LABELS)))

@lru_cache
def _classifier():
    if CHOSEN == "tfidf":
        return joblib.load(MODELS / "ticket_tfidf_v1.pkl")
    import torch
    net = make_mlp()
    net.load_state_dict(torch.load(MODELS / "ticket_mlp_v1.pt", weights_only=True))
    return net.eval()

def classify_ticket(text):
    model = _classifier()
    if CHOSEN == "tfidf":
        p, names = model.predict_proba([text])[0], model.classes_
    else:
        import torch
        with torch.no_grad():
            p = torch.softmax(model(torch.from_numpy(embed([light_clean(text)]))), 1)[0].numpy()
        names = LABELS
    i = int(np.argmax(p))
    return str(names[i]), float(p[i])