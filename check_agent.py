from src.agent import run_agent
from src.memory import Memory
from src.report import md_table, emit

cases = [("ORD000266 was delivered so late, what do I get?", 104, 100),
         ("Order ORD000047 arrived late", 58, 50), ("ORD000009 reached after a long wait", 30, 50),
         ("ORD000001 was a bit late", 29, 0), ("ORD000002 was fine, just checking the status", 8, 0),
         ("ORD999999 never reached me", None, None), ("Where is ORD00026?", None, None),
         ("How long does a card refund take?", None, None)]
rows = []
for n, (msg, delay, inr) in enumerate(cases, 1):
    r = run_agent(msg, Memory())
    names = [t["action"] for t in r["trace"] if t["action"] != "refuse"]
    comp = next((t["observation"] for t in r["trace"] if t["action"] == "check_delay_compensation"), {})
    if n <= 5:
        ok = (comp.get("delay_min"), comp.get("compensation_inr")) == (delay, inr)
    else:
        ok = {6: names == ["get_order_details"], 7: names == [], 8: r["answer"].endswith("[P02]")}[n]
    rows.append([n, msg, ", ".join(names) or "none", comp.get("compensation_inr", "-"), "yes" if ok else "NO"])
invalid = [[repr(m), run_agent(m, Memory())["answer"]] for m in ["Where is ORD00026?", "   ", "ORD999999 never reached me"]]
emit("agent_scenarios", md_table(["#", "message", "tools", "INR", "matches"], rows),
     md_table(["invalid input", "answer"], invalid))