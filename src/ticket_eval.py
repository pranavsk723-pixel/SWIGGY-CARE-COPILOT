"""Shared split and metrics for the two ticket classifiers."""
from sklearn.metrics import confusion_matrix, f1_score, precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from src.data import read_tickets
from src.report import RAW, md_table
from src.text import LABELS

def split():
    t = read_tickets(RAW / "tickets.csv")
    return train_test_split(t, test_size=0.2, stratify=t.category, random_state=42)

def report(y, pred):
    p, r, f, _ = precision_recall_fscore_support(y, pred, labels=LABELS, zero_division=0)
    cm = confusion_matrix(y, pred, labels=LABELS)
    return [md_table(["category", "precision", "recall", "F1"],
                     [[c, float(a), float(b), float(d)] for c, a, b, d in zip(LABELS, p, r, f)]),
            f"Macro-F1: {f1_score(y, pred, average='macro'):.4f}",
            md_table(["true \\ predicted"] + LABELS, [[c] + row.tolist() for c, row in zip(LABELS, cm)])]