# Content QA & Sanitization Studio

A lightweight Flask and SQLite web application for pre-publish document quality assurance, automated issue detection, remediation drafting, and editorial approval workflows.

## Key Features
- **Multi-Format Document Intake:** Extracts text from `.docx`, `.pdf`, `.txt`, and `.md` uploads (including Word tables) or accepts pasted draft copy directly.
- **Automated QA Scoring & Checks:** Evaluates drafts across:
  - **Structure** (missing top-level headings)
  - **Accessibility** (visual/chart/banner references lacking alt text)
  - **Placeholders** (`lorem ipsum`, `TBD`, `TODO`, `[insert ...]`, `coming soon`)
  - **Freshness** (outdated year references such as `2020–2024`)
  - **Links** (non-production `localhost`, insecure `http://`, or broken placeholder URLs)
  - **Readability & Grammar** (average sentence length and repeated consecutive words)
- **Dual-Mode Remediation Engine:**
  - Uses **Groq LLM** (`llama-3.3-70b-versatile`) when `GROQ_API_KEY` is configured in the environment.
  - Falls back automatically to an **offline rule-based sanitizer** when no API key is set.
- **Editorial Review & Export:** Side-by-side original vs. sanitized comparison, editable output, **Approve & Save** / **Reject** workflow, one-click **Copy Output**, unsaved-edit warning, and downloadable **JSON QA report** (`/audit/<id>/report.json`).
- **Low-Profile Archive UI:** Clean, structured interface (`static/app.css` and `static/app.js`) with a quiet, filterable archive sidebar for past runs.

## Tech Stack
- **Backend:** Python, Flask, SQLite
- **Document Parsing:** `pypdf`, `python-docx`
- **Frontend:** HTML (Jinja2), Custom CSS & Vanilla JavaScript
- **Testing:** `pytest`

## Project Structure
- `app.py` — Flask routes, QA analyzer, remediation engine, and SQLite layer
- `requirements.txt` — Pinned Python dependencies
- `sample_data/sample_draft.txt` — Sample document containing common QA issues
- `static/app.css` — Editorial UI styles and responsive layout
- `static/app.js` — Archive filter, copy-to-clipboard, and unsaved-edit guard
- `templates/base.html` — Shared layout and topbar
- `templates/index.html` — Document intake and filterable archive
- `templates/review.html` — Findings table, diff editor, and approval controls
- `tests/test_qa.py` — Automated unit and integration tests
- `uploads/` — Uploaded document storage (ignored by Git)

## Quick Start

### 1. Clone & Install Dependencies
    git clone https://github.com/saipriya1763/content-qa-sanitizer.git
    cd content-qa-sanitizer
    python -m pip install -r requirements.txt

### 2. Run Automated Tests
    python -m pytest -v

### 3. Start the Application
    python app.py

Open `http://127.0.0.1:5001` in your browser.

### Optional: Enable Live LLM Remediation
Without an API key, the app runs using its built-in offline rule-based sanitizer. To enable live Groq rewrites for your current PowerShell session:

    $env:GROQ_API_KEY="gsk_your_api_key_here"
    python app.py

Do not commit API keys to the repository.

## Usage Workflow
1. Upload a file (or test with `sample_data/sample_draft.txt`) and optionally supply visual alt text.
2. Click **Run QA & Draft Fixes** to generate a QA score, severity-tagged findings table, and suggested sanitized draft.
3. Review or edit the **Sanitized Output**, copy it if needed, and select **Approve & Save** or **Reject (Keep Original)**.
4. Click **Export JSON** to download `qa_report_<id>.json` with full audit metadata and findings.
