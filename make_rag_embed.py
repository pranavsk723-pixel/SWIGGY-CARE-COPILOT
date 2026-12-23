from sklearn.metrics.pairwise import cosine_similarity
from src.rag import section_chunks, fixed_chunks, cosine_sim
from src.text import embed
from src.report import emit

A, B = embed([c["text"] for c in section_chunks()]), embed([c["text"] for c in fixed_chunks()])
assert A.shape[1] == B.shape[1] == 384
diffs = [abs(cosine_sim(a, b) - cosine_similarity(a[None].astype(float), b[None].astype(float))[0, 0])
         for a in A for b in B[:3]]
assert len(diffs) >= 20 and max(diffs) < 1e-6
emit("rag_embed", f"Shapes: {A.shape}, {B.shape}. Pairs: {len(diffs)}. Largest difference: {max(diffs):.2e}")