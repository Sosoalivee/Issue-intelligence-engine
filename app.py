from pathlib import Path
from flask import Flask, request, jsonify, render_template
from ml_engine import IssueIntelligenceEngine

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "combined_bug_reports.csv"

app = Flask(__name__)
engine = IssueIntelligenceEngine()

@app.route("/")
def home():
    return render_template("index.html", stats=engine.stats())

@app.route("/api/status")
def status():
    return jsonify({"ready": engine.is_ready, "stats": engine.stats()})

@app.route("/api/search", methods=["POST"])
def search():
    payload = request.get_json(silent=True) or {}
    summary = str(payload.get("summary", "")).strip()
    description = str(payload.get("description", "")).strip()
    project = str(payload.get("project", "")).strip()

    if not summary and not description:
        return jsonify({"error": "Enter a bug summary or description."}), 400
    if not engine.is_ready:
        return jsonify({"error": "The ML engine is not ready. Check the dataset and restart the app."}), 503

    results = engine.search(summary, description, project=project, top_k=10)
    return jsonify({"query": {"summary": summary, "description": description},
                    "count": len(results), "results": results})

@app.route("/api/projects")
def projects():
    return jsonify({"projects": engine.projects()})

if __name__ == "__main__":
    if DATA_PATH.exists():
        print(f"Loading dataset: {DATA_PATH}")
        engine.load_and_train(DATA_PATH)
    else:
        print("Dataset not found. Add data/combined_bug_reports.csv and restart.")
    app.run(host="127.0.0.1", port=5000, debug=False)
