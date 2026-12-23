"""Part E: Perceive, Reason, Act, Observe."""
import re
from src import tools
from src.llm import build_prompt, mock_llm
from src.rag import MIN_SCORE
from src.text import classify_ticket

LATE = r"\b(late|delay\w*|compensat\w*|wait\w*)\b"
MEMORY_Q = r"remind me|what did i (ask|say)|what is my name"
POLICY_TOO = r"\b(refund|cancel\w*|promo|coupon|policy|timeline)\b"
INTRO = r"\b([Ii] am|[Mm]y name is)\s+[A-Z][a-z]+"

def _step(thought, action, action_input, observation):
    return {"thought": thought, "action": action, "action_input": action_input, "observation": observation}

def run_agent(message, session):
    trace, chunks = [], []
    msg = message.strip()

    def finish(answer):
        session.add_ai(answer)
        return {"answer": answer, "trace": trace}

    def refuse(reason, answer):
        trace.append(_step(reason, "refuse", message, answer))
        return finish(answer)

    if not msg:
        session.add_user(message)
        return refuse("Empty message.", "Sorry, I received an empty message. Could you tell me how I can help?")
    # Perceive
    ids = re.findall(r"\bORD\d+\w*", msg, re.I)
    bad = [i for i in ids if not re.fullmatch(r"ORD\d{6}", i)]
    past = session.recall(msg)
    session.add_user(msg)
    if bad:
        return refuse("Malformed order ID.", f"Sorry, {bad[0]} is not a valid order ID. It should be ORD followed by six digits.")
    category, _ = classify_ticket(msg)
    order_id = ids[0] if ids else None
    memory_q = bool(re.search(MEMORY_Q, msg, re.I))
    late = bool(re.search(LATE, msg, re.I))
    if not order_id and late and not memory_q:
        order_id = session.facts.get("order_id")

    def act(thought, name, arg):
        obs = getattr(tools, name)(arg)
        trace.append(_step(thought, name, arg, obs))
        return obs

    # Reason and Act
    facts = session.facts
    fact_text = (f"Customer name: {facts.get('name', 'unknown')}; city: {facts.get('city', 'unknown')}; "
                 f"last order: {facts.get('order_id', 'none')}.")
    if memory_q:
        if re.search(r"what did i (ask|say)", msg, re.I) and past:
            top = past[0]
            first = f"In turn {top['turn']} you asked: {top['text']}"
            trace.append(_step("Memory question: use vector recall.", "recall", msg, top))
        else:
            first = f"Your name is {facts.get('name', 'unknown')} and your order is {facts.get('order_id', 'unknown')}."
            trace.append(_step("Memory question: use key facts.", "key_facts", msg, dict(facts)))
        chunks.append({"source": "MEMORY", "text": first})
    elif order_id:
        details = act(f"Class {category}; order ID known, fetch it.", "get_order_details", order_id)
        if "error" in details:
            return finish(f"Sorry, I could not find order {order_id}. Please check the ID and try again.")
        comp = act("Apply the delay policy.", "check_delay_compensation", order_id)
        act("Check refund risk for internal follow-up.", "predict_refund_risk", order_id)
        chunks.append({"source": comp["policy_id"], "text":
                       f"Order {order_id} had a delay of {comp['delay_min']} minutes. "
                       f"Compensation due is INR {comp['compensation_inr']}."})
    elif re.search(INTRO, msg):
        chunks.append({"source": "MEMORY", "text": f"Hello, I have noted this. {fact_text}"})
        trace.append(_step("Introduction: store facts.", "key_facts", msg, dict(facts)))
    if not memory_q and (not order_id and not re.search(INTRO, msg) or order_id and re.search(POLICY_TOO, msg, re.I)):
        res = act(f"Class {category}; policy question.", "search_policy", msg)["results"]
        if res and res[0]["score"] >= MIN_SCORE:
            chunks += [{"source": r["id"], "text": r["text"]} for r in res]
    # Observe
    if chunks:
        chunks.append({"source": "MEMORY", "text": fact_text})
        chunks += [{"source": "MEMORY", "text": f"Turn {p['turn']}: {p['text']}"} for p in past]
        for t in trace:
            if t["action"] in ("get_order_details", "predict_refund_risk"):
                chunks.append({"source": "TOOL", "text": str(t["observation"])})
    extra = [{"role": "key facts", "text": fact_text}]
    extra += [{"role": f"recalled turn {p['turn']}", "text": p["text"]} for p in past]
    prompt = build_prompt(msg, chunks, session.history_for_prompt() + extra)
    return finish(mock_llm(prompt))