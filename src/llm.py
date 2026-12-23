"""Part D: prompt builder and deterministic mock LLM (no network)."""
import re
from src.report import ROOT

REFUSAL = "No policy found for this question."

def build_prompt(query, chunks, history):
    static = (ROOT / "prompts" / "system_prompt.md").read_text(encoding="utf-8").strip()
    context = "\n".join(f"[{c['source']}] {' '.join(c['text'].split())}" for c in chunks) or "INSUFFICIENT"
    past = "\n".join(f"{h['role']}: {' '.join(h['text'].split())}" for h in history) or "(none)"
    return f"{static}\n\n## Context\n{context}\n\n## History\n{past}\n\n## Question\n{' '.join(query.split())}"

def mock_llm(prompt):
    context = prompt.split("\n## Context\n", 1)[1].split("\n\n## History", 1)[0]
    m = re.match(r"\[(P\d\d|MEMORY)\] (.*)", context.split("\n")[0])
    if not m:
        return REFUSAL
    tag, body = m.groups()
    body = re.sub(r"^#+\s*P\d\d\s*-\s*", "", body)
    return f"{' '.join(body.split()[:75])} [{tag}]"