import re
from src.rag import handbook, section_chunks, fixed_chunks
from src.report import md_table, emit

text = handbook()
fx = fixed_chunks(text)
bad = []
for i, c in enumerate(fx[1:], 1):
    start = i * 200
    if re.match(r"\w\w", text[start - 1:start + 1]):
        bad.append([c["id"], repr(c["text"][:60]), "starts mid-word"])
emit("rag_chunks", f"Section chunks: {len(section_chunks(text))}. Fixed-size chunks: {len(fx)}.",
     md_table(["chunk", "start of text", "problem"], bad[:3]))
     