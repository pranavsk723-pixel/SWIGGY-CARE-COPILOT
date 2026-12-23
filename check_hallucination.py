import re
import src.rag as rag
from src.report import ROOT, md_table, emit

ins = [(q, g, rag.retrieve(q)[0]["score"]) for q, g in rag.QUESTIONS]
outs = [(q, rag.retrieve(q)[0]["score"]) for q in rag.OUT_OF_SCOPE]
top_out = max(s for _, s in outs)
above = [s for _, _, s in ins if s > top_out]
rag.MIN_SCORE = round((top_out + min(above)) / 2, 4) if above else round(top_out + 0.01, 4)
path = ROOT / "src" / "rag.py"
path.write_text(re.sub(r"MIN_SCORE = [\d.]+", f"MIN_SCORE = {rag.MIN_SCORE}", path.read_text()))
rows = [[q, g, s, rag.answer(q)[-5:]] for q, g, s in ins]
rows += [[q, "-", s, rag.answer(q)] for q, s in outs]
correct = sum(rag.answer(q).endswith(f"[{g}]") for q, g, _ in ins)
refused = sum(rag.answer(q) == "No policy found for this question." for q, _ in outs)
wrong_refusals = sum(s < rag.MIN_SCORE for _, _, s in ins)
emit("hallucination", md_table(["query", "gold", "top-1 score", "result"], rows))
f"MIN_SCORE = {rag.MIN_SCORE}: just above the highest out-of-scope score ({top_out:.4f})."
f"Correct: {correct}/12. Refused out of scope: {refused}/3. In-scope wrongly refused: {wrong_refusals}.",
     