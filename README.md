# Issue Intelligence Engine

A full-stack prototype for finding potentially duplicate software bug reports.

## Architecture

- Frontend: HTML, CSS, JavaScript
- Backend: Flask REST API
- ML: TF-IDF + cosine similarity
- Data: GitBugs combined bug-report CSV

## 1. Put your dataset in place

Create this folder and copy your existing combined dataset into it:

`data/combined_bug_reports.csv`

The CSV must contain these columns:

- `Issue id`
- `Summary`
- `Description`
- `Project`

Your existing `/content/combined_bug_reports.csv` from Colab is the file to download and place here.

## 2. Install and run on Windows

Open PowerShell in this project folder:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Open `http://127.0.0.1:5000` in your browser.

The first startup fits the TF-IDF vectorizer on the dataset, so it can take a little time. Keep the terminal open while using the app.

## 3. API

### `GET /api/status`
Returns engine readiness and dataset statistics.

### `GET /api/projects`
Returns project names available for filtering.

### `POST /api/search`

Example JSON:

```json
{
  "summary": "Firefox crashes when opening a new tab",
  "description": "The browser closes unexpectedly after opening a new tab.",
  "project": "firefox"
}
```

Returns up to 10 ranked candidates, with issue ID, project, summary, description and cosine similarity.

## 4. Evaluation

To run the initial Firefox evaluation, put your parsed official duplicate relationships in:

`data/duplicate_links.csv`

Required columns: `Project`, `Issue_A`, `Issue_B`.

Then run:

```powershell
py evaluate.py
```

The script reports Recall@5, Recall@10 and MRR using pair-based evaluation. Its protocol is intentionally close to the first Colab baseline. It is not a full query-level multi-positive evaluation.

## Important limitations

- Similarity is not a calibrated probability and does not prove two reports are duplicates.
- Unlabelled pairs are not necessarily true negatives.
- The prototype uses lexical TF-IDF matching; semantic embeddings and reranking are planned improvements.
- The model is trained locally at app startup and is not persisted as a model file.
- The UI is a prototype, not a production security-hardened service.
