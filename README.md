# Issue Intelligence Engine

An NLP-powered bug-report retrieval system that identifies potentially duplicate and semantically similar software issues.

The system helps developers find previously reported bugs by retrieving similar issue reports based on their summaries, descriptions, and project information.

## Features

- Search for potentially duplicate bug reports.
- Retrieve and rank similar issues using textual similarity.
- Hybrid retrieval using TF-IDF and sentence embeddings.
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
| Semantic Representation | Sentence Transformers |
| Similarity Measurement | Cosine Similarity |
| Evaluation | Recall@5, Recall@10, MRR |

## Dataset

This project uses bug-report data from **GitBugs**, a collection of bug reports from popular open-source projects.

### Original Dataset

- **GitHub Repository:** https://github.com/av9ash/gitbugs
- **Hugging Face Dataset:** https://huggingface.co/datasets/av9ash/GitBugs
- **Research Paper:** https://arxiv.org/abs/2504.09651

The original repository includes bug reports from nine projects:

- Cassandra
- Firefox
- Hadoop
- HBase
- Mozilla Core
- VS Code
- SeaMonkey
- Spark
- Thunderbird

### Dataset Configuration

The preprocessed combined dataset used by this application is approximately 423 MB. It is not included in this repository because GitHub does not allow individual files larger than 100 MB.

To run the application:

1. Visit the original GitBugs repository.
2. Download the relevant project bug-report CSV files.
3. Prepare the combined dataset in the format expected by the application.
4. Place the resulting CSV at `data/combined_bug_reports.csv`.

The expected dataset columns are:

- `Issue id`
- `Summary`
- `Description`
- `Project`

The expected local directory structure is:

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
└── README.md
```

**Note:** The original dataset contains project-specific CSV files. The combined CSV used by this project is a preprocessed version and may require additional preparation.

### License and Attribution

GitBugs is released under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

If you use or redistribute the original dataset, follow its attribution requirements and cite the original work:

```bibtex
@article{patil2025gitbugs,
  title={GitBugs: Bug Reports for Duplicate Detection,
  Retrieval Augmented Generation, Triage, and More},
  author={Patil, Avinash},
  journal={arXiv preprint arXiv:2504.09651},
  year={2025}
}
```

## Project Architecture

The application consists of three main components:

1. **Frontend:** Provides an interface for entering bug summaries and descriptions and viewing similar issue reports.
2. **Backend:** Flask handles user requests and exposes REST API endpoints.
3. **ML Engine:** Processes bug reports, generates textual representations, computes similarity scores, and retrieves relevant candidates.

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

Place the prepared combined dataset at:

```text
data/combined_bug_reports.csv
```

Ensure that the required columns are available.

### 6. Run the application

```bash
py app.py
```

Open the application in your browser:

http://127.0.0.1:5000

The application may take some time during initial startup while the retrieval components are prepared.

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

The API returns up to 10 ranked candidate reports with issue IDs, project names, summaries, descriptions, and similarity scores.

## Model Evaluation

The retrieval system is evaluated using parsed duplicate relationships.

The evaluation file is:

`data/duplicate_links.csv`

Required columns:

- `Project`
- `Issue_A`
- `Issue_B`

Run the evaluation:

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
- Introduce advanced reranking techniques.
- Expand evaluation datasets and query-level evaluation.
- Improve scalability for larger bug-report collections.
- Enhance the user interface and search experience.

## Repository

GitHub: https://github.com/Sosoalivee/-issue-intelligence-engine

## Acknowledgements

Thanks to the GitBugs project and its contributors for making the bug-report dataset publicly available for research and development.
