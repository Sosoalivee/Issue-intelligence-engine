# Issue Intelligence Engine

An NLP-powered bug-report retrieval system that identifies potentially duplicate and semantically similar software issues using a hybrid TF-IDF and sentence-embedding approach.

The system helps developers find previously reported issues by retrieving similar bug reports based on their summaries, descriptions, and project information.

## Features

- Search for potentially duplicate bug reports.
- Retrieve and rank similar issues based on textual similarity.
- Combine TF-IDF and sentence-embedding similarity for hybrid retrieval.
- Filter search results by project.
- Evaluate retrieval performance using Recall@5, Recall@10, and Mean Reciprocal Rank (MRR).
- Access the retrieval engine through Flask REST API endpoints.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Text Processing | NLP |
| Feature Extraction | TF-IDF |
| Semantic Representation | Sentence Embeddings |
| Similarity Measurement | Cosine Similarity |
| Evaluation | Recall@5, Recall@10, MRR |

## Project Architecture

The application consists of three main components:

1. **Frontend:** Provides an interface for entering bug summaries and descriptions and viewing similar issue reports.
2. **Backend:** Flask handles user requests and exposes REST API endpoints.
3. **ML Engine:** Processes bug reports, generates textual representations, computes similarity scores, and retrieves the most relevant candidates.

## Dataset Setup

The original combined bug-report dataset is approximately 423 MB and is not included in this repository because it exceeds GitHub's individual file-size limit.

You must obtain the dataset separately before running the application.

### Expected Dataset Structure

Place the dataset inside the `data/` directory:

```text
IE/
├── data/
│   ├── combined_bug_reports.csv
│   └── duplicate_links.csv
├── static/
├── templates/
├── app.py
├── ml_engine.py
├── evaluate.py
├── requirements.txt
├── README.md
└── .gitignore
```

The `combined_bug_reports.csv` file should contain these columns:

- `Issue id`
- `Summary`
- `Description`
- `Project`

The `duplicate_links.csv` file contains parsed duplicate relationships and is used for evaluation. Its required columns are:

- `Project`
- `Issue_A`
- `Issue_B`

**Note:** The large dataset is excluded through `.gitignore`. It remains local and is not uploaded to this repository.

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Sosoalivee/-issue-intelligence-engine.git
cd -issue-intelligence-engine
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

### 3. Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Add the dataset

Download or obtain the original combined bug-report dataset and place it at:

```text
data/combined_bug_reports.csv
```

### 6. Run the application

```bash
py app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

The application may take some time during initial startup while the text-processing and retrieval components are prepared.

## API Endpoints

The Flask application provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/status` | Returns engine readiness and dataset statistics. |
| GET | `/api/projects` | Returns available project names. |
| POST | `/api/search` | Retrieves similar bug reports. |

### Example Search Request

**Endpoint:** `POST /api/search`

Example JSON input:

```json
{
  "summary": "Firefox crashes when opening a new tab",
  "description": "The browser closes unexpectedly after opening a new tab.",
  "project": "firefox"
}
```

The API returns up to 10 ranked candidate reports containing issue IDs, project names, summaries, descriptions, and similarity scores.

## Model Evaluation

The retrieval system is evaluated using parsed duplicate relationships.

Ensure that `data/duplicate_links.csv` is available before running the evaluation.

Execute:

```bash
py evaluate.py
```

The evaluation reports:

- **Recall@5:** Measures whether relevant duplicate reports appear within the top 5 retrieved results.
- **Recall@10:** Measures whether relevant duplicate reports appear within the top 10 retrieved results.
- **Mean Reciprocal Rank (MRR):** Measures the ranking position of the first relevant result.

The evaluation uses a pair-based protocol and is intended to compare retrieval performance against the initial baseline.

## Limitations

- Similarity scores are not calibrated probabilities and do not guarantee that two reports are duplicates.
- Unlabelled issue pairs are not necessarily true negative examples.
- Retrieval performance depends on the quality and coverage of the available bug-report dataset.
- Evaluation uses a pair-based protocol rather than full query-level multi-positive evaluation.
- The application is a prototype and is not intended as a production security-hardened service.

## Future Improvements

- Improve semantic retrieval and ranking performance.
- Introduce more advanced reranking techniques.
- Expand evaluation datasets and query-level evaluation.
- Improve scalability for larger bug-report collections.
- Enhance the user interface and search experience.

## Repository

GitHub: https://github.com/Sosoalivee/-issue-intelligence-engine
