import math
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from src.data import read_tickets
from src.text import preprocess, tfidf_manual
from src.report import RAW, md_table, emit

t = read_tickets(RAW / "tickets.csv")
corpus = [preprocess(s) for s in t.ticket_text]
rows = []
for name, vec in [("Bag of Words", CountVectorizer(analyzer=preprocess)),
                  ("TF-IDF", TfidfVectorizer(analyzer=preprocess))]:
    X = vec.fit_transform(t.ticket_text)
    rows.append([name, len(vec.vocabulary_), str(X.shape), 100 * (1 - X.nnz / (X.shape[0] * X.shape[1]))])
i = next(j for j, d in enumerate(corpus) if "refund" in d)
d = corpus[i]
count, n_docs = d.count("refund"), sum("refund" in x for x in corpus)
tf, idf = count / len(d), math.log(len(corpus) / n_docs)
top = sorted(((w, tfidf_manual(corpus, i, w)) for w in set(d)), key=lambda x: -x[1])[:5]
emit("tfidf", md_table(["matrix", "vocabulary", "shape", "% zeros"], rows),
     f"Ticket index {i}: {t.ticket_text[i]}\n\nTokens: {d}",
     f"TF = {count}/{len(d)} = {tf:.6f}\n\nIDF = ln({len(corpus)}/{n_docs}) = {idf:.6f}\n\n"
     f"TF x IDF = {tf * idf:.6f}; function returns {tfidf_manual(corpus, i, 'refund'):.6f}",
     md_table(["term", "score"], top))