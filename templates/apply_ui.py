from pathlib import Path

root = Path(__file__).resolve().parent
(root / "static").mkdir(exist_ok=True)
(root / "templates").mkdir(exist_ok=True)

(root / "static" / "app.css").write_text(
    """
:root {
  --bg: #f6f7f9;
  --surface: #ffffff;
  --ink: #111827;
  --muted: #6b7280;
  --line: #e5e7eb;
  --accent: #0f172a;
  --accent-2: #0284c7;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.5;
}
.topbar {
  background: var(--surface);
  border-bottom: 1px solid var(--line);
  position: sticky;
  top: 0;
  z-index: 20;
}
.topbar-inner {
  max-width: 1160px;
  margin: 0 auto;
  padding: 14px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  color: var(--ink);
  font-weight: 600;
  letter-spacing: -0.01em;
}
.brand-mark {
  width: 10px;
  height: 10px;
  border-radius: 2px;
  background: var(--accent-2);
}
.shell {
  max-width: 1160px;
  margin: 0 auto;
  padding: 28px 20px 56px;
}
.grid-main {
  display: grid;
  grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr);
  gap: 24px;
  align-items: start;
}
@media (max-width: 920px) {
  .grid-main { grid-template-columns: 1fr; }
}
.panel {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 22px;
}
.panel-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--line);
}
.panel-title { margin: 0; font-size: 1rem; font-weight: 600; }
.panel-sub { font-size: 0.82rem; color: var(--muted); }
.field { margin-bottom: 16px; }
.field label {
  display: block;
  font-size: 0.82rem;
  font-weight: 600;
  color: #374151;
  margin-bottom: 6px;
}
.control {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 10px 12px;
  font-size: 0.9rem;
  background: #fff;
  color: var(--ink);
}
.control:focus {
  outline: none;
  border-color: var(--accent-2);
  box-shadow: 0 0 0 3px rgba(2, 132, 199, 0.12);
}
textarea.control {
  resize: vertical;
  min-height: 150px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.84rem;
}
.btn-primary-pro {
  background: var(--accent);
  color: #fff;
  border: 0;
  border-radius: 8px;
  padding: 10px 16px;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
}
.btn-primary-pro:hover { background: #1e293b; }
.btn-ghost {
  background: #fff;
  color: #374151;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 8px 12px;
  font-size: 0.85rem;
  text-decoration: none;
  cursor: pointer;
}
.btn-approve {
  background: #0f766e;
  color: #fff;
  border: 0;
  border-radius: 8px;
  padding: 9px 15px;
  font-size: 0.88rem;
  font-weight: 500;
  cursor: pointer;
}
.btn-reject {
  background: #fff;
  color: #991b1b;
  border: 1px solid #fecaca;
  border-radius: 8px;
  padding: 9px 15px;
  font-size: 0.88rem;
  cursor: pointer;
}
.kpis {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-bottom: 18px;
}
.kpi {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 14px 16px;
}
.kpi-label {
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
}
.kpi-val { font-size: 1.35rem; font-weight: 600; margin-top: 2px; }
.tbl { width: 100%; border-collapse: collapse; font-size: 0.86rem; }
.tbl th, .tbl td {
  padding: 9px 10px;
  border-bottom: 1px solid var(--line);
  text-align: left;
  vertical-align: top;
}
.tbl th {
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--muted);
  font-weight: 600;
}
.pill {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.74rem;
  font-weight: 500;
  border: 1px solid var(--line);
  background: #f9fafb;
  color: #374151;
}
.pill-high { background: #fef2f2; border-color: #fecaca; color: #991b1b; }
.pill-med { background: #fffbeb; border-color: #fde68a; color: #92400e; }
.diff-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
@media (max-width: 820px) { .diff-grid { grid-template-columns: 1fr; } }
.flash {
  padding: 10px 14px;
  border-radius: 8px;
  border: 1px solid #bae6fd;
  background: #f0f9ff;
  color: #0c4a6e;
  font-size: 0.86rem;
  margin-bottom: 16px;
}
.trailer { margin-top: 8px; }
.trailer-filter {
  width: 100%;
  border: 1px solid var(--line);
  border-radius: 7px;
  padding: 7px 10px;
  font-size: 0.82rem;
  color: var(--ink);
  background: #fafafa;
  margin-bottom: 10px;
}
.trailer-list { list-style: none; margin: 0; padding: 0; }
.trailer-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 8px 2px;
  border-bottom: 1px solid #f1f5f9;
  font-size: 0.82rem;
}
.trailer-row:last-child { border-bottom: 0; }
.trailer-link {
  color: #374151;
  text-decoration: none;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.trailer-link:hover { text-decoration: underline; }
.trailer-meta { color: var(--muted); font-size: 0.74rem; flex-shrink: 0; }
""".strip(),
    encoding="utf-8",
)

(root / "static" / "app.js").write_text(
    """
document.addEventListener("DOMContentLoaded", () => {
  const q = document.getElementById("trailerSearch");
  if (q) {
    q.addEventListener("input", () => {
      const v = q.value.toLowerCase().trim();
      document.querySelectorAll("[data-trailer-item]").forEach((el) => {
        el.style.display = el.dataset.search.includes(v) ? "" : "none";
      });
    });
  }
  const copyBtn = document.getElementById("copySanitized");
  const box = document.getElementById("approvedText");
  if (copyBtn && box) {
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(box.value);
        copyBtn.textContent = "Copied";
        setTimeout(() => { copyBtn.textContent = "Copy Output"; }, 1400);
      } catch {}
    });
  }
  const form = document.getElementById("reviewForm");
  let dirty = false;
  if (box && form) {
    box.addEventListener("input", () => { dirty = true; });
    form.addEventListener("submit", () => { dirty = false; });
    window.addEventListener("beforeunload", (e) => {
      if (dirty) { e.preventDefault(); e.returnValue = ""; }
    });
  }
});
""".strip(),
    encoding="utf-8",
)

(root / "templates" / "base.html").write_text(
    """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Content QA Studio</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='app.css') }}">
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="/"><span class="brand-mark"></span><span>Content QA &amp; Sanitization Studio</span></a>
      <span class="panel-sub">Pre-Publish Governance</span>
    </div>
  </header>
  <main class="shell">
    {% for c, m in get_flashed_messages(with_categories=true) %}
      <div class="flash">{{ m }}</div>
    {% endfor %}
    {% block content %}{% endblock %}
  </main>
  <script src="{{ url_for('static', filename='app.js') }}"></script>
</body>
</html>
""".strip(),
    encoding="utf-8",
)

(root / "templates" / "index.html").write_text(
    """
{% extends "base.html" %}
{% block content %}
<div class="grid-main">
  <section class="panel">
    <div class="panel-head">
      <h1 class="panel-title">Document Intake &amp; QA Check</h1>
      <span class="panel-sub">.docx, .pdf, .txt, .md</span>
    </div>
    <form method="post" enctype="multipart/form-data">
      <div class="field">
        <label for="doc_file">Source Document</label>
        <input id="doc_file" type="file" name="doc_file" class="control">
      </div>
      <div class="field">
        <label for="alt_text">Visual Alt Text (Accessibility)</label>
        <input id="alt_text" name="alt_text" class="control" placeholder="Describe charts, diagrams, or banners">
      </div>
      <div class="field">
        <label for="raw_text">Draft Copy</label>
        <textarea id="raw_text" name="raw_text" class="control" placeholder="Paste draft text to scan for placeholders, outdated years, links, and grammar..."></textarea>
      </div>
      <button class="btn-primary-pro" type="submit">Run QA &amp; Draft Fixes</button>
    </form>
  </section>
  <aside class="panel trailer">
    <div class="panel-head">
      <h2 class="panel-title">Archive</h2>
      <span class="panel-sub">{{ audits|length }}</span>
    </div>
    <input id="trailerSearch" class="trailer-filter" type="search" placeholder="Filter past runs...">
    <ul class="trailer-list">
      {% for a in audits %}
        <li class="trailer-row" data-trailer-item data-search="{{ (a.filename ~ ' ' ~ a.review_status)|lower }}">
          <a class="trailer-link" href="/audit/{{ a.id }}">#{{ a.id }} {{ a.filename }}</a>
          <span class="trailer-meta">{{ a.qa_score }}% · {{ a.review_status }}</span>
        </li>
      {% else %}
        <li class="trailer-row"><span class="trailer-meta">No prior runs.</span></li>
      {% endfor %}
    </ul>
  </aside>
</div>
{% endblock %}
""".strip(),
    encoding="utf-8",
)

(root / "templates" / "review.html").write_text(
    """
{% extends "base.html" %}
{% block content %}
<div class="panel-head" style="border:0;padding-top:0">
  <h1 class="panel-title" style="font-size:1.25rem">Audit #{{ row.id }} — {{ row.filename }}</h1>
  <div style="display:flex;gap:8px">
    <a class="btn-ghost" href="/audit/{{ row.id }}/report.json">Export JSON</a>
    <a class="btn-ghost" href="/">New Check</a>
  </div>
</div>
<div class="kpis">
  <div class="kpi"><div class="kpi-label">QA Score</div><div class="kpi-val">{{ row.qa_score }}%</div></div>
  <div class="kpi"><div class="kpi-label">Avg Sentence</div><div class="kpi-val">{{ row.avg_sentence_len }} w</div></div>
  <div class="kpi"><div class="kpi-label">Status</div><div class="kpi-val" style="font-size:1.05rem">{{ row.review_status }}</div></div>
</div>
<section class="panel" style="margin-bottom:20px">
  <div class="panel-head">
    <h2 class="panel-title">Findings</h2>
    <span class="panel-sub">{{ findings|length }} flagged</span>
  </div>
  <table class="tbl">
    <thead><tr><th>Severity</th><th>Category</th><th>Finding</th><th>Remediation</th></tr></thead>
    <tbody>
      {% for f in findings %}
        <tr>
          <td><span class="pill {% if f.severity == 'High' %}pill-high{% elif f.severity == 'Medium' %}pill-med{% endif %}">{{ f.severity }}</span></td>
          <td>{{ f.category }}</td>
          <td>{{ f.message }}</td>
          <td>{{ f.fix }}</td>
        </tr>
      {% else %}
        <tr><td colspan="4" class="panel-sub">No issues detected.</td></tr>
      {% endfor %}
    </tbody>
  </table>
</section>
<form id="reviewForm" method="post" class="panel">
  <div class="panel-head">
    <h2 class="panel-title">Editorial Approval</h2>
    <span class="panel-sub">{{ row.llm_mode }}</span>
  </div>
  <div class="diff-grid">
    <div class="field">
      <label>Original</label>
      <textarea class="control" rows="11" readonly>{{ row.original_text }}</textarea>
    </div>
    <div class="field">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
        <label for="approvedText" style="margin:0">Sanitized Output</label>
        <button id="copySanitized" type="button" class="btn-ghost" style="padding:3px 9px;font-size:.76rem">Copy Output</button>
      </div>
      <textarea id="approvedText" name="approved_text" class="control" rows="11">{{ row.approved_text or row.suggested_text }}</textarea>
    </div>
  </div>
  <div style="display:flex;gap:10px">
    <button class="btn-approve" name="action" value="approve" type="submit">Approve &amp; Save</button>
    <button class="btn-reject" name="action" value="reject" type="submit">Reject (Keep Original)</button>
  </div>
</form>
{% endblock %}
""".strip(),
    encoding="utf-8",
)

print("UI_UPDATED")