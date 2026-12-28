import storage
from dashboard import create_app
from notifier import build_message


def test_message_has_problem_fix_and_log_link():
    problems = [{"name": "Disk full", "line": "No space left on device", "fix": "Clean old builds."}]
    text = build_message("web-app", 7, "http://jenkins/job/web-app/7/", problems)
    assert "web-app #7" in text
    assert "Disk full" in text
    assert "Clean old builds." in text
    assert text.endswith("http://jenkins/job/web-app/7/console")


def test_dashboard_shows_failures(tmp_path):
    db = str(tmp_path / "test.db")
    conn = storage.connect(db)
    storage.save_failure(conn, "web-app", 7, "http://jenkins/job/web-app/7/",
                         [{"name": "Disk full", "line": "", "fix": ""}])
    conn.close()

    client = create_app(db).test_client()
    page = client.get("/").data.decode()
    assert "web-app" in page
    assert "Disk full" in page
    assert client.get("/health").get_json() == {"status": "ok"}