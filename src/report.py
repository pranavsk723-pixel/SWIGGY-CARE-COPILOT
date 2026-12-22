"""Small helpers shared by the root scripts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC, MODELS, DOCS = ROOT / "data" / "raw", ROOT / "data" / "processed", ROOT / "models", ROOT / "docs"
for _p in (PROC, MODELS, DOCS):
    _p.mkdir(parents=True, exist_ok=True)

def md_table(headers, rows):
    def fmt(v):
        if isinstance(v, float):
            return f"{v:.4f}"
        return str(v).replace("|", "/").replace("\n", " ")
    out = ["| " + " | ".join(map(str, headers)) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(fmt(v) for v in r) + " |" for r in rows]
    return "\n".join(out)

def emit(name, *blocks):
    """Print blocks and save them to docs/_<name>_draft.md."""
    text = "\n\n".join(blocks) + "\n"
    print(text)
    (DOCS / f"_{name}_draft.md").write_text(text, encoding="utf-8")