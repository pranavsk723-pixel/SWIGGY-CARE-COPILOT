from src.agent import run_agent
from src.memory import Memory
from src.report import md_table, emit

turns = ["Hi, I am Aarav from Pune.", "My order ORD000266 was very late.", "Will I get any compensation for it?",
         "Also what is the refund timeline for UPI?", "Can I use two promo codes next time?",
         "How do I change my registered mobile number?", "Do Gold members get free delivery?",
         "The app freezes on the cart page.", "What is the cancellation fee after the restaurant accepts?",
         "Is Cash on Delivery allowed for a 2500 rupee order?",
         "Remind me which order I complained about and what is my name?",
         "What did I ask earlier about changing my number?"]
s, rows = Memory(), []
for i, msg in enumerate(turns, 1):
    recalled = ", ".join(f"turn {p['turn']} ({p['score']:.3f})" for p in s.recall(msg)) or "-"
    r = run_agent(msg, s)
    used = ", ".join(t["action"] for t in r["trace"]) or "-"
    rows.append([i, msg, r["answer"], used, s.buffer_tokens(), "yes" if s.dropped() else "no", recalled])
emit("agent_session", md_table(["turn", "user", "answer", "tools / memory", "buffer tokens", "dropped", "recalled"], rows))