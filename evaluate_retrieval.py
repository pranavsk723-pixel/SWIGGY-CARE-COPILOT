from src.rag import QUESTIONS, section_chunks, fixed_chunks, embed_chunks, retrieve, keyword_retrieve
from src.report import md_table, emit

sec, fx = section_chunks(), fixed_chunks()
sec_v, fx_v = embed_chunks(sec), embed_chunks(fx)
methods = {"semantic section": lambda q: retrieve(q, store=sec_v),
           "semantic fixed": lambda q: retrieve(q, store=fx_v),
           "keyword (section)": lambda q: keyword_retrieve(q, sec)}
hits = {m: [0, 0] for m in methods}
rows = []
for q, gold in QUESTIONS:
    row = [q, gold]
    for m, f in methods.items():
        res = f(q)
        hits[m][0] += gold in res[0]["policies"]
        hits[m][1] += any(gold in r["policies"] for r in res)
        row.append(f"{res[0]['id']} ({'ok' if gold in res[0]['policies'] else 'miss'})")
    rows.append(row)
summary = [[m, f"{a}/12 ({a / 0.12:.1f}%)", f"{b}/12 ({b / 0.12:.1f}%)"] for m, (a, b) in hits.items()]
emit("rag_eval", md_table(["method", "hit@1", "hit@3"], summary),
     md_table(["question", "gold"] + list(methods), rows))
     