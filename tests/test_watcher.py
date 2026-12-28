import storage
import watcher


class FakeJenkins:
    """Pretends to be Jenkins, so tests run without a real Jenkins server."""

    def get_jobs(self):
        return [
            {"name": "web-app", "lastCompletedBuild": {
                "number": 7, "result": "FAILURE", "url": "http://jenkins/job/web-app/7/"}},
            {"name": "api", "lastCompletedBuild": {
                "number": 3, "result": "SUCCESS", "url": "http://jenkins/job/api/3/"}},
            {"name": "new-job", "lastCompletedBuild": None},
        ]

    def get_console_log(self, build_url):
        return "ERROR: java.net.BindException: Address already in use\nFinished: FAILURE"


def test_new_failure_is_saved_and_sent(monkeypatch):
    sent = []
    monkeypatch.setattr(watcher, "send_telegram", lambda text: sent.append(text))
    conn = storage.connect(":memory:")

    assert watcher.check_once(FakeJenkins(), conn) == 1
    assert storage.already_seen(conn, "web-app", 7)
    assert "Port already in use" in sent[0]


def test_same_failure_is_not_sent_twice(monkeypatch):
    sent = []
    monkeypatch.setattr(watcher, "send_telegram", lambda text: sent.append(text))
    conn = storage.connect(":memory:")

    watcher.check_once(FakeJenkins(), conn)
    assert watcher.check_once(FakeJenkins(), conn) == 0
    assert len(sent) == 1