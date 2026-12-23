from src.rag import save_store, load_store, retrieve

save_store()
print(len(load_store()), "chunks saved")
for h in retrieve("Can I use two coupons together?"):
    print(h["id"], round(h["score"], 4))