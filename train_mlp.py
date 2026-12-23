import torch
from torch import nn
from src.text import LABELS, embed, light_clean, make_mlp
from src.ticket_eval import split, report
from src.report import MODELS, md_table, emit

torch.manual_seed(42)
tr, te = split()
Xtr = torch.from_numpy(embed(tr.ticket_text.map(light_clean)))
Xte = torch.from_numpy(embed(te.ticket_text.map(light_clean)))
ytr = torch.tensor([LABELS.index(c) for c in tr.category])
net = make_mlp()
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(net.parameters(), lr=1e-3, weight_decay=1e-4)
log = []
net.train()
for epoch in range(1, 151):
    opt.zero_grad()
    logits = net(Xtr)
    loss = loss_fn(logits, ytr)
    loss.backward()
    opt.step()
    if epoch % 10 == 0:
        log.append([epoch, float(loss.item())])
net.eval()
with torch.no_grad():
    pred = [LABELS[i] for i in net(Xte).argmax(1).tolist()]
    train_acc = float((net(Xtr).argmax(1) == ytr).float().mean())
torch.save(net.state_dict(), MODELS / "ticket_mlp_v1.pt")
emit("tickets_mlp", "Adam, lr=0.001, 150 epochs, dropout 0.3 and weight decay 1e-4.",
     md_table(["epoch", "training loss"], log), *report(te.category, pred),
     f"Train accuracy {train_acc:.4f}. TODO: two sentences on overfitting, and why these regularisers.")