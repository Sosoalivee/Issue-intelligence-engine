const form = document.getElementById("searchForm");
const summaryInput = document.getElementById("summary");
const descriptionInput = document.getElementById("description");
const projectSelect = document.getElementById("project");
const resultsBox = document.getElementById("results");
const messageBox = document.getElementById("message");
const searchButton = document.getElementById("searchButton");

async function loadStatus() {
  try {
    const response = await fetch("/api/status");
    const data = await response.json();
    document.getElementById("engineStatus").textContent = data.ready ? "● ENGINE READY" : "○ ENGINE NOT READY";
    document.getElementById("reportCount").textContent = data.stats.reports.toLocaleString();
    document.getElementById("featureCount").textContent = data.stats.features.toLocaleString();
    document.getElementById("projectCount").textContent = data.stats.projects;
    if (data.ready) {
      const p = await fetch("/api/projects");
      const projectData = await p.json();
      projectData.projects.forEach(name => {
        const option = document.createElement("option");
        option.value = name;
        option.textContent = name;
        projectSelect.appendChild(option);
      });
    }
  } catch (error) {
    document.getElementById("engineStatus").textContent = "● SERVER OFFLINE";
  }
}

function showError(text) {
  messageBox.classList.add("hidden");
  resultsBox.innerHTML = `<div class="error">${escapeHtml(text)}</div>`;
  document.getElementById("resultCount").textContent = "ERROR";
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c]));
}
function renderResults(results) {
  resultsBox.innerHTML = "";
  messageBox.classList.add("hidden");
  if (!results.length) {
    resultsBox.innerHTML = '<div class="empty-state"><h3>No matching reports found</h3><p>Try adding more detail or searching all projects.</p></div>';
    return;
  }
  results.forEach((item, index) => {
    const card = document.createElement("article");
    card.className = "result";
    card.innerHTML = `
      <div class="result-top">
        <span class="issue">#${escapeHtml(item.issue_id)} · RANK ${index + 1}</span>
        <span class="score">${item.similarity_percent}% similarity</span>
      </div>
      <h3>${escapeHtml(item.summary || "No summary available")}</h3>
      <p>${escapeHtml(item.description || "No description available")}</p>
      <div class="project">${escapeHtml(item.project)}</div>`;
    resultsBox.appendChild(card);
  });
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const summary = summaryInput.value.trim();
  const description = descriptionInput.value.trim();
  if (!summary && !description) {
    showError("Please enter a bug summary or description.");
    return;
  }
  searchButton.disabled = true;
  searchButton.textContent = "Searching…";
  resultsBox.innerHTML = "";
  messageBox.classList.remove("hidden");
  messageBox.innerHTML = "<h3>Searching existing reports…</h3><p>Comparing your report with the dataset.</p>";
  try {
    const response = await fetch("/api/search", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({summary, description, project: projectSelect.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Search failed.");
    document.getElementById("resultCount").textContent = `${data.count} FOUND`;
    renderResults(data.results);
  } catch (error) {
    showError(error.message);
  } finally {
    searchButton.disabled = false;
    searchButton.innerHTML = 'Find similar issues <span>→</span>';
  }
});
loadStatus();
