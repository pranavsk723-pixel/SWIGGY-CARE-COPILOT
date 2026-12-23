import json
import time
import urllib.error
import urllib.request
import pandas as pd
from src.report import PROC, DOCS

def call(path, body):
    req = urllib.request.Request("http://127.0.0.1:8000" + path, json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    t = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            code, out = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        code, out = e.code, e.read().decode()
    ms = (time.perf_counter() - t) * 1000
    return (f"### POST {path} ({code}, {ms:.1f} ms)\n\nRequest:\n```json\n{json.dumps(body)}\n```\n"
            f"Response:\n```json\n{out}\n```\n")

df = pd.read_csv(PROC / "orders_clean.csv").drop(columns="refund_requested")
o1, o2 = json.loads(df.head(2).to_json(orient="records"))
cases = [("/predict-risk", [o1, o2, {**o1, "order_hour": 99}]),
         ("/triage", [{"text": "my order is very late"}, {"text": "money debited but no order"}, {"text": "   "}]),
         ("/ask", [{"message": "ORD000266 was late", "session_id": "a"},
                   {"message": "How long does a card refund take?", "session_id": "a"},
                   {"message": "hello"}])]
log = "# API log\n\nStart command: `python -m uvicorn app:app --port 8000`\n\n"
log += "\n".join(call(p, b) for p, bodies in cases for b in bodies)
(DOCS / "api_log.md").write_text(log, encoding="utf-8")
print(log)