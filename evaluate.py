"""
Evaluate the TF-IDF retrieval baseline against official duplicate links.

Expected:
  data/combined_bug_reports.csv
  data/duplicate_links.csv

duplicate_links.csv must have columns:
  Project, Issue_A, Issue_B

This script evaluates each available labelled pair in both directions.
It reports pair-based Recall@5, Recall@10 and MRR, matching the initial
Firefox experiment's basic protocol. This is a baseline, not a complete
query-level multi-positive evaluation.
"""
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA = Path("data/combined_bug_reports.csv")
LABELS = Path("data/duplicate_links.csv")

df = pd.read_csv(DATA, low_memory=False)
links = pd.read_csv(LABELS, dtype=str)

for col in ["Issue id", "Summary", "Description", "Project"]:
    df[col] = df[col].fillna("").astype(str).str.strip()

df["Bug_Text"] = df["Summary"] + " " + df["Summary"] + " " + df["Description"]

# Start with Firefox, matching the initial project experiment.
project_name = "firefox"
subset = df[df["Project"].str.lower() == project_name].copy().reset_index(drop=True)
subset["Issue_ID_str"] = subset["Issue id"].astype(str).str.strip()
id_to_index = {issue: i for i, issue in enumerate(subset["Issue_ID_str"])}

labels = links[links["Project"].str.lower() == project_name]
pairs = set()
for _, row in labels.iterrows():
    a, b = str(row["Issue_A"]).strip(), str(row["Issue_B"]).strip()
    if a != b and a in id_to_index and b in id_to_index:
        pairs.add(tuple(sorted((a, b))))

if not pairs:
    raise SystemExit("No matching Firefox duplicate pairs. Check label IDs and Project values.")

vectorizer = TfidfVectorizer(
    stop_words="english", max_features=20000,
    ngram_range=(1, 2), sublinear_tf=True
)
matrix = vectorizer.fit_transform(subset["Bug_Text"].fillna(""))

ranks = []
queries = []
for a, b in pairs:
    queries.extend([(a, b), (b, a)])

for query_id, target_id in queries:
    qi, ti = id_to_index[query_id], id_to_index[target_id]
    scores = cosine_similarity(matrix[qi], matrix).ravel()
    scores[qi] = -1
    # Rank is the position of the known linked report among all candidates.
    rank = int((scores > scores[ti]).sum()) + 1
    ranks.append(rank)

ranks = pd.Series(ranks)
print(f"Project: {project_name}")
print(f"Reports: {len(subset)}")
print(f"Unique official pairs: {len(pairs)}")
print(f"Queries evaluated: {len(ranks)}")
print(f"Recall@5:  {(ranks <= 5).mean():.4f} ({(ranks <= 5).mean()*100:.2f}%)")
print(f"Recall@10: {(ranks <= 10).mean():.4f} ({(ranks <= 10).mean()*100:.2f}%)")
print(f"MRR:       {(1 / ranks).mean():.4f}")
