import io, json, os, re, sqlite3, urllib.request
from datetime import datetime
from flask import Flask, Response, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename
from pypdf import PdfReader
from docx import Document

BASE = os.path.abspath(os.path.dirname(__file__))
env_file = os.path.join(BASE, ".env")
if os.path.exists(env_file):
    with open(env_file, "r", encoding="utf-8") as _f:
        for _line in _f:
            _line = _line.strip()
            if _line and not _line.startswith("#") and "=" in _line:
                _k, _v = _line.split("=", 1)
                os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))
DB_PATH = os.path.join(BASE, "qa_studio.db")
UPLOAD_DIR = os.path.join(BASE, "uploads")
ALLOWED = {"txt", "md", "pdf", "docx"}
OUTDATED_YEARS = {"2020", "2021", "2022", "2023", "2024"}
PLACEHOLDERS = [r"\blorem ipsum\b", r"\bTBD\b", r"\bTODO\b", r"\[insert [^\]]+\]", r"\bcoming soon\b"]

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-qa-studio-key"
app.config["UPLOAD_FOLDER"] = UPLOAD_DIR

def db():
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    return c

def extract_text(path, ext):
    if ext == "docx":
        doc = Document(path)
        parts = [p.text for p in doc.paragraphs if p.text.strip()]
        for t in doc.tables:
            for r in t.rows:
                parts.append(" | ".join(cell.text.strip() for cell in r.cells))
        return "\n".join(parts)
    if ext == "pdf":
        reader = PdfReader(path)
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()

def llm_rewrite(text, findings):
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    summary = "; ".join(f["message"] for f in findings[:6]) or "Polish clarity and conciseness."
    fallback = re.sub(r"\blorem ipsum\b", "Enterprise teams streamline publishing with structured QA.", text, flags=re.I)
    fallback = re.sub(r"\b(TBD|TODO)\b", "[Pending Verification]", fallback)
    fallback = re.sub(r"\b202[0-4]\b", "2026", fallback)
    if not api_key:
        return fallback, "Offline rule-based remediation (set GROQ_API_KEY for live LLM rewrite)."
    try:
        payload = json.dumps({
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": "Sanitize business text: fix placeholders, outdated years, accessibility wording, and improve readability. Return only revised text."},
                {"role": "user", "content": f"Issues: {summary}\n\nText:\n{text[:4000]}"}
            ],
            "temperature": 0.2
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://api.groq.com/openai/v1/chat/completions",
            data=payload,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json", "User-Agent": "qa-studio/1.0"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip(), "Groq LLM rewrite"
    except Exception as exc:
        return fallback, f"Fallback remediation ({exc})"

def analyze_document(text, has_alt_text=False):
    findings = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not any(l.startswith("#") for l in lines[:3]):
        findings.append({"category": "Structure", "severity": "Medium", "message": "Missing top-level heading.", "fix": "Add a clear # Title at the top."})
    if not has_alt_text and re.search(r"!\[[^\]]*\]|<img|image|diagram|chart|banner", text, re.I):
        findings.append({"category": "Accessibility", "severity": "High", "message": "Image/visual reference lacks explicit alt text.", "fix": "Provide descriptive alt text for screen readers."})
    for pat in PLACEHOLDERS:
        if re.search(pat, text, re.I):
            findings.append({"category": "Placeholder", "severity": "High", "message": f"Placeholder pattern detected: {pat}", "fix": "Replace with verified copy or remove before release."})
    for yr in sorted(OUTDATED_YEARS):
        if re.search(rf"\b{yr}\b", text):
            findings.append({"category": "Freshness", "severity": "Medium", "message": f"Outdated year reference ({yr}) found.", "fix": f"Verify whether {yr} should be updated to 2026."})
    for url in re.findall(r"https?://[^\s)>]+", text):
        if "localhost" in url or "example.com/broken" in url or "http://" in url:
            findings.append({"category": "Links", "severity": "High", "message": f"Risky or non-production URL: {url}", "fix": "Replace with HTTPS production URL."})
    words = re.findall(r"[A-Za-z]+", text)
    sentences = max(1, len(re.findall(r"[.!?]+", text)))
    avg_len = round(len(words) / sentences, 1)
    if avg_len > 26:
        findings.append({"category": "Readability", "severity": "Low", "message": f"Average sentence length is {avg_len} words.", "fix": "Split long sentences for scannability."})
    for m in re.finditer(r"\b([A-Za-z]{2,})\s+\1\b", text, re.I):
        findings.append({"category": "Grammar", "severity": "Low", "message": f'Repeated word: "{m.group(0)}"', "fix": f'Remove duplicate "{m.group(1)}".'})
    score = max(0, 100 - sum(25 if f["severity"] == "High" else 12 if f["severity"] == "Medium" else 5 for f in findings))
    return score, avg_len, findings

def init_db():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    with db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS audits (
            id INTEGER PRIMARY KEY AUTOINCREMENT, filename TEXT NOT NULL, source_type TEXT NOT NULL,
            qa_score INTEGER NOT NULL, avg_sentence_len REAL NOT NULL, findings_json TEXT NOT NULL,
            original_text TEXT NOT NULL, suggested_text TEXT NOT NULL, llm_mode TEXT NOT NULL,
            review_status TEXT DEFAULT 'Pending Review', approved_text TEXT DEFAULT '', created_at TEXT NOT NULL)""")

@app.route("/", methods=["GET", "POST"])
def index():
    init_db()
    if request.method == "POST":
        title = (request.form.get("doc_name") or "pasted_draft.txt").strip()
        alt_provided = bool((request.form.get("alt_text") or "").strip())
        text = (request.form.get("raw_text") or "").strip()
        ext = "txt"
        f = request.files.get("doc_file")
        if f and f.filename:
            ext = f.filename.rsplit(".", 1)[-1].lower() if "." in f.filename else "txt"
            if ext not in ALLOWED:
                flash("Supported formats: .docx, .pdf, .txt, .md", "danger")
                return redirect(url_for("index"))
            safe = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{secure_filename(f.filename)}"
            p = os.path.join(UPLOAD_DIR, safe)
            f.save(p)
            title = f.filename
            text = extract_text(p, ext)
        if alt_provided:
            text = f"[Alt Text: {request.form.get('alt_text').strip()}]\n" + text
        score, avg_len, findings = analyze_document(text, has_alt_text=alt_provided)
        suggested, mode = llm_rewrite(text, findings)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with db() as c:
            cur = c.execute("""INSERT INTO audits (filename,source_type,qa_score,avg_sentence_len,findings_json,original_text,suggested_text,llm_mode,created_at)
                             VALUES (?,?,?,?,?,?,?,?,?)""", (title, ext.upper(), score, avg_len, json.dumps(findings), text, suggested, mode, now))
            aid = cur.lastrowid
        return redirect(url_for("review", audit_id=aid))
    with db() as c:
        rows = c.execute("SELECT * FROM audits ORDER BY id DESC").fetchall()
    return render_template("index.html", audits=rows)

@app.route("/audit/<int:audit_id>", methods=["GET", "POST"])
def review(audit_id):
    init_db()
    with db() as c:
        row = c.execute("SELECT * FROM audits WHERE id=?", (audit_id,)).fetchone()
        if not row:
            return redirect(url_for("index"))
        if request.method == "POST":
            action = request.form.get("action")
            approved = request.form.get("approved_text", row["suggested_text"])
            status = "Approved" if action == "approve" else "Rejected"
            final_text = approved if status == "Approved" else row["original_text"]
            c.execute("UPDATE audits SET review_status=?, approved_text=? WHERE id=?", (status, final_text, audit_id))
            flash(f"Audit #{audit_id} marked as {status}.", "success")
            return redirect(url_for("review", audit_id=audit_id))
    findings = json.loads(row["findings_json"])
    return render_template("review.html", row=row, findings=findings)

@app.route("/audit/<int:audit_id>/report.json")
def report_json(audit_id):
    init_db()
    with db() as c:
        row = c.execute("SELECT * FROM audits WHERE id=?", (audit_id,)).fetchone()
    payload = {
        "id": row["id"], "filename": row["filename"], "qa_score": row["qa_score"],
        "avg_sentence_len": row["avg_sentence_len"], "review_status": row["review_status"],
        "llm_mode": row["llm_mode"], "findings": json.loads(row["findings_json"]),
        "final_text": row["approved_text"] or row["suggested_text"]
    }
    return Response(json.dumps(payload, indent=2), mimetype="application/json",
                    headers={"Content-Disposition": f"attachment; filename=qa_report_{audit_id}.json"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5001)

