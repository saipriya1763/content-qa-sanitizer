import io, pytest, app as qa

@pytest.fixture
def client(tmp_path):
    qa.DB_PATH = str(tmp_path / "qa.db")
    qa.UPLOAD_DIR = str(tmp_path / "uploads")
    qa.app.config["UPLOAD_FOLDER"] = qa.UPLOAD_DIR
    qa.app.config["TESTING"] = True
    qa.init_db()
    with qa.app.test_client() as c:
        yield c

def test_analysis_flags_issues():
    score, avg_len, findings = qa.analyze_document("Lorem ipsum 2022 http://localhost/x image chart the the end.", has_alt_text=False)
    cats = {f["category"] for f in findings}
    assert score < 70
    assert {"Placeholder", "Freshness", "Links", "Accessibility", "Grammar"} <= cats

def test_upload_and_approve(client):
    data = {"doc_file": (io.BytesIO(b"# Guide 2023\nTBD copy."), "draft.txt")}
    res = client.post("/", data=data, follow_redirects=False)
    assert res.status_code == 302
    loc = res.headers["Location"]
    assert client.get(loc).status_code == 200
    post_res = client.post(loc, data={"action": "approve", "approved_text": "# Guide 2026\nVerified copy."}, follow_redirects=True)
    assert b"Approved" in post_res.data