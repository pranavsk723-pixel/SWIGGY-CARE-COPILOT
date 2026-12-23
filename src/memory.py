"""Part E: conversation buffer, key facts and vector memory."""
import re
from src.rag import cosine_sim
from src.text import embed

MAX_CONTEXT_TOKENS = 150

class Memory:
    def __init__(self):
        self.buffer, self.facts, self.vectors, self.turn = [], {}, [], 0

    def add_user(self, text):
        self.turn += 1
        self.buffer.append({"role": "user", "text": text})
        for key, pat in [("name", r"\b(?:I am|i am|My name is|my name is)\s+([A-Z][a-z]+)"),
                         ("city", r"\b[Ff]rom\s+([A-Z][a-z]+)"), ("order_id", r"\b(ORD\d{6})\b")]:
            found = re.findall(pat, text)
            if found:
                self.facts[key] = found[-1]
        if text.strip():
            self.vectors.append({"turn": self.turn, "text": text, "vector": embed([text])[0]})

    def add_ai(self, text):
        self.buffer.append({"role": "AI", "text": text})

    def recall(self, query, k=2):
        if not self.vectors:
            return []
        q = embed([query])[0]
        res = [{"turn": v["turn"], "text": v["text"], "score": cosine_sim(q, v["vector"])} for v in self.vectors]
        return sorted(res, key=lambda r: -r["score"])[:k]

    def history_for_prompt(self):
        kept, used = [], 0
        for turn in reversed(self.buffer):
            n = len(turn["text"].split())
            if used + n > MAX_CONTEXT_TOKENS:
                break
            kept.append(turn)
            used += n
        return kept[::-1]

    def buffer_tokens(self):
        return sum(len(t["text"].split()) for t in self.history_for_prompt())

    def dropped(self):
        return len(self.history_for_prompt()) < len(self.buffer)
