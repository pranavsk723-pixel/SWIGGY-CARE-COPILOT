import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from src.data import read_tickets
from src.text import clean_text
from src.report import RAW, md_table, emit

nltk.download("wordnet", quiet=True)
t = read_tickets(RAW / "tickets.csv")
words = sorted({w for s in t.ticket_text for w in clean_text(s)})
stem, lem = PorterStemmer().stem, WordNetLemmatizer().lemmatize
diff = [[w, stem(w), lem(w, "v")] for w in words if stem(w) != lem(w, "v")]
emit("text_report",
     md_table(["original", "cleaned"], [[s, " ".join(clean_text(s))] for s in t.ticket_text.head(5)]),
     md_table(["word", "Porter stem", "WordNet lemma (verb)"], diff[:3]),
     "TODO: you chose stemming; explain why it suits care routing.",
     md_table(["category", "tickets"], t.category.value_counts().items()))