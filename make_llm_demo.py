from src.llm import build_prompt, mock_llm
from src.rag import retrieve

q = "Can I use two coupons together?"
p = build_prompt(q, [{"source": h["id"], "text": h["text"]} for h in retrieve(q)], [])
print(p, "\n\n---\n", mock_llm(p))
assert mock_llm(p) == mock_llm(p)
print(mock_llm(build_prompt("unknown", [], [])))