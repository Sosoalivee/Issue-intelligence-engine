from pathlib import Path
import re
import math

REQUIRED_COLUMNS = {"Issue id", "Summary", "Description", "Project"}

class IssueIntelligenceEngine:
    """TF-IDF retrieval engine for finding potentially duplicate bug reports."""

    def __init__(self):
        self.df = None
        self.vectorizer = None
        self.matrix = None
        self.is_ready = False

    @staticmethod
    def _clean_text(value):
        if value is None:
            return ""
        if isinstance(value, float) and math.isnan(value):
            return ""
        text = str(value).strip()
        if text.lower() in {"", "nan", "<na>", "nat"}:
            return ""
        return re.sub(r"\s+", " ", text)

    def load_and_train(self, csv_path):
        import pandas as pd
        from sklearn.feature_extraction.text import TfidfVectorizer

        df = pd.read_csv(csv_path, low_memory=False)
        missing = REQUIRED_COLUMNS - set(df.columns)
        if missing:
            raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

        for col in ["Issue id", "Summary", "Description", "Project"]:
            df[col] = df[col].apply(self._clean_text)

        df = df[df["Issue id"] != ""].copy()
        df["Bug_Text"] = (
            df["Summary"] + " " + df["Summary"] + " " + df["Description"]
        ).str.strip()
        df = df[df["Bug_Text"] != ""].drop_duplicates(
            subset=["Project", "Issue id"], keep="first"
        ).reset_index(drop=True)

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=20000,
            ngram_range=(1, 2),
            sublinear_tf=True
        )
        self.matrix = self.vectorizer.fit_transform(df["Bug_Text"])
        self.df = df
        self.is_ready = True
        return self.stats()

    def stats(self):
        if not self.is_ready:
            return {"reports": 0, "features": 0, "projects": 0}
        return {
            "reports": int(len(self.df)),
            "features": int(self.matrix.shape[1]),
            "projects": int(self.df["Project"].nunique())
        }

    def projects(self):
        if not self.is_ready:
            return []
        return sorted(self.df["Project"].dropna().unique().tolist())

    def search(self, summary, description="", project="", top_k=10):
        if not self.is_ready:
            raise RuntimeError("Engine has not been trained.")

        from sklearn.metrics.pairwise import cosine_similarity

        query_text = (summary + " " + summary + " " + description).strip()
        query_vector = self.vectorizer.transform([query_text])
        scores = cosine_similarity(query_vector, self.matrix).ravel()

        candidates = self.df.copy()
        if project:
            mask = candidates["Project"].str.lower() == project.lower()
            # If the selected project has no rows, return no results.
            candidate_indices = candidates.index[mask].tolist()
        else:
            candidate_indices = candidates.index.tolist()

        ranked = sorted(candidate_indices, key=lambda idx: scores[idx], reverse=True)
        output = []
        for idx in ranked:
            score = float(scores[idx])
            if score <= 0:
                continue
            row = self.df.iloc[idx]
            output.append({
                "issue_id": str(row["Issue id"]),
                "project": str(row["Project"]),
                "summary": str(row["Summary"]),
                "description": str(row["Description"])[:700],
                "similarity": round(score, 4),
                "similarity_percent": round(score * 100, 1)
            })
            if len(output) >= top_k:
                break
        return output
