# Issue Intelligence Engine

An NLP-powered bug-report retrieval system that identifies potentially duplicate and semantically similar software issues using a hybrid TF-IDF and sentence-embedding approach.

## Architecture

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Flask REST API
- **Machine Learning:** TF-IDF, sentence embeddings, cosine similarity
- **Dataset:** GitBugs combined bug-report dataset

## 1. Dataset Setup

Place the dataset in:

`data/combined_bug_reports.csv`

The CSV should contain the following columns:

- `Issue id`
- `Summary`
- `Description`
- `Project`

The large dataset is excluded from this repository through `.gitignore`. You must provide your own copy locally before running the application.

## 2. Installation and Execution

Open PowerShell in the project directory:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Open `http://127.0.0.1:5000` in your browser.

## 3. API Endpoints

- `GET /api/status` – Returns engine readiness and dataset statistics.
- `GET /api/projects` – Returns available project names.
- `POST /api/search` – Searches for potentially duplicate bug reports.

Example request:

```json
{
  "summary": "Firefox crashes when opening a new tab",
  "description": "The browser closes unexpectedly after opening a new tab.",
  "project": "firefox"
}
```

Returns up to 10 ranked candidate reports with their issue IDs, project names, summaries, descriptions, and similarity scores.

## 4. Evaluation

Place parsed duplicate relationships in:

`data/duplicate_links.csv`

Required columns: `Project`, `Issue_A`, `Issue_B`.

Run the evaluation:

```powershell
py evaluate.py
```

The evaluation reports Recall@5, Recall@10, and Mean Reciprocal Rank (MRR) using pair-based evaluation.

## Limitations

- Similarity scores are not calibrated probabilities and do not prove that two reports are duplicates.
- Unlabelled pairs are not necessarily true negative examples.
- Evaluation uses a pair-based protocol rather than full query-level multi-positive evaluation.
- The prototype is not a production security-hardened service.
<<<<<<< HEAD
=======

>>>>>>> origin/main
