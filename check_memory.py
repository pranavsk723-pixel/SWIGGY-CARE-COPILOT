from src.memory import Memory, MAX_CONTEXT_TOKENS

m = Memory()
for t in ["Hi, I am Aarav from Pune."] + ["please check my order again now"] * 40:
    m.add_user(t)
assert m.buffer_tokens() <= MAX_CONTEXT_TOKENS and m.dropped()
assert m.facts.get("name") == "Aarav" and m.facts.get("city") == "Pune"
print("OK", m.buffer_tokens(), m.recall("who am I, Aarav?", k=1)[0]["turn"])