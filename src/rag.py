"""Part D: chunking, retrieval and grounded answers."""
import json
import re
from functools import lru_cache
import numpy as np
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from src.llm import build_prompt, mock_llm
from src.report import RAW, PROC
from src.text import embed

MIN_SCORE = 0.2072  # overwritten by check_hallucination.py
STORE = PROC / "policy_chunks.json"
QUESTIONS = [
    ("My food reached after an hour, do I get anything for the wait?", "P01"),
    ("How long until the money is back in my bank account after cancelling?", "P02"),
    ("They forgot to include my raita", "P03"),
    ("The biryani was stone cold and soggy when it arrived", "P04"),
    ("Amount debited from my UPI but the order did not go through", "P05"),
    ("Can I pay by cash for a 3000 rupee order?", "P06"),
    ("I changed my mind right after placing the order, any charge?", "P07"),
    ("Can I use two coupons together?", "P08"),
    ("I got a new SIM and need to update my registered number", "P09"),
    ("The app freezes whenever I open the cart", "P10"),
    ("Do Gold members pay delivery fee on small orders?", "P11"),
    ("Nobody solved my issue for three days, who do I talk to?", "P12"),
]
OUT_OF_SCOPE = ["What is the capital of Australia?", "Recommend a good laptop under 60000 rupees",
                "How do I invest in mutual funds?"]

def handbook():
    return (RAW / "policies.md").read_text(encoding="utf-8")

def section_spans(text):
    starts = [(m.start(), m.group(1)) for m in re.finditer(r"^## (P\d\d)", text, re.M)]
    ends = [s for s, _ in starts[1:]] + [len(text)]
    return {pid: (s, e) for (s, pid), e in zip(starts, ends)}

def section_chunks(text=None):
    text = text or handbook()
    return [{"id": pid, "text": text[s:e].strip(), "policies": [pid]}
            for pid, (s, e) in section_spans(text).items()]

def fixed_chunks(text=None, size=200):
    text = text or handbook()
    spans = section_spans(text)
    return [{"id": f"F{i // size:03d}", "text": text[i:i + size],
             "policies": [p for p, (s, e) in spans.items() if i < e and i + size > s]}
            for i in range(0, len(text), size)]

def cosine_sim(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

def embed_chunks(chunks):
    V = embed([c["text"] for c in chunks])
    return [{**c, "vector": v.tolist()} for c, v in zip(chunks, V)]

def save_store():
    STORE.write_text(json.dumps(embed_chunks(section_chunks())), encoding="utf-8")

@lru_cache
def load_store():
    return json.loads(STORE.read_text(encoding="utf-8"))

def retrieve(query, k=3, store=None):
    store = store or load_store()
    q = embed([query])[0]
    res = [{"id": c["id"], "text": c["text"], "policies": c["policies"],
            "score": cosine_sim(q, c["vector"])} for c in store]
    return sorted(res, key=lambda r: -r["score"])[:k]

def _words(s):
    return set(re.findall(r"[a-z0-9]+", s.lower())) - ENGLISH_STOP_WORDS

def keyword_retrieve(query, chunks, k=3):
    q = _words(query)
    return sorted(({**c, "score": len(q & _words(c["text"]))} for c in chunks),
                  key=lambda r: -r["score"])[:k]

def answer(query):
    hits = retrieve(query)
    chunks = [{"source": h["id"], "text": h["text"]} for h in hits] if hits[0]["score"] >= MIN_SCORE else []
    return mock_llm(build_prompt(query, chunks, []))