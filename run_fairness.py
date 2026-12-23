from src.train import load_split, metrics
from src.predict import load_model, RISK_THRESHOLD
from src.report import md_table, emit

_, Xte, _, yte, test = load_split()
prob = load_model("v2")["model"].predict_proba(Xte)[:, 1]
res, rows = {}, []
for g in ["Metro", "Tier-2"]:
    m = (test.city_tier == g).to_numpy()
    r = metrics(yte[m], prob[m], RISK_THRESHOLD)
    res[g] = [float((prob[m] >= RISK_THRESHOLD).mean()), r["recall"], r["precision"]]
    rows.append([g, int(m.sum()), int(yte[m].sum())] + res[g])
gap = [abs(a - b) for a, b in zip(res["Metro"], res["Tier-2"])]
rows.append(["absolute gap", "", ""] + gap)
emit("fairness", md_table(["group", "n", "positives", "predicted risky share", "recall", "precision"], rows))
    