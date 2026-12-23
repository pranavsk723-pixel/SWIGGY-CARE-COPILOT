import joblib
import torch
from sklearn.metrics import f1_score
from src.text import LABELS, embed, light_clean, make_mlp, classify_ticket
from src.ticket_eval import split
from src.report import MODELS, md_table, emit

_, te = split()
net = make_mlp()
net.load_state_dict(torch.load(MODELS / "ticket_mlp_v1.pt", weights_only=True))
net.eval()
with torch.no_grad():
    X = torch.from_numpy(embed(te.ticket_text.map(light_clean)))
    preds = {"mlp": [LABELS[i] for i in net(X).argmax(1).tolist()]}
preds["tfidf"] = list(joblib.load(MODELS / "ticket_tfidf_v1.pkl").predict(te.ticket_text))
macro = {n: float(f1_score(te.category, p, average="macro")) for n, p in preds.items()}
per = {n: f1_score(te.category, p, labels=LABELS, average=None) for n, p in preds.items()}
rows = [["macro-F1", macro["tfidf"], macro["mlp"]]]
rows += [[c, float(per["tfidf"][i]), float(per["mlp"][i])] for i, c in enumerate(LABELS)]
errors, seen = [], set()
for name in sorted(preds, key=macro.get, reverse=True):
    if len(errors) >= 5:
        break
    for text, true, pred in zip(te.ticket_text, te.category, preds[name]):
        if true != pred and text not in seen:
            seen.add(text)
            errors.append([name, text, true, pred, "TODO cause"])
emit("tickets_compare", md_table(["score", "TF-IDF", "MLP"], rows),
     md_table(["classifier", "ticket", "true", "predicted", "likely cause"], errors),
     "TODO: which classifier you choose and why (set CHOSEN in src/text.py).")
print(classify_ticket("my order has not arrived and it is late"))