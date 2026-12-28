import requests


class JenkinsClient:
    """Talks to the Jenkins REST API."""

    def __init__(self, url, user, token):
        self.url = url.rstrip("/")
        # Jenkins API login = username + API token
        self.auth = (user, token) if user else None

    def get_jobs(self):
        """Return every job with its last completed build (number, result, url)."""
        params = {"tree": "jobs[name,url,lastCompletedBuild[number,result,url]]"}
        response = requests.get(f"{self.url}/api/json", params=params,
                                auth=self.auth, timeout=10)
        response.raise_for_status()  # stop with an error if Jenkins says 401, 404, 500...
        return response.json().get("jobs", [])

    def get_console_log(self, build_url):
        """Return the full console log text of one build."""
        response = requests.get(build_url.rstrip("/") + "/consoleText",
                                auth=self.auth, timeout=20)
        response.raise_for_status()
        return response.text