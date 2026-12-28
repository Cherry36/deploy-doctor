import time

import requests

import config
import storage
from analyzer import analyze
from jenkins_client import JenkinsClient
from notifier import build_message, send_telegram


def check_once(client, conn):
    """Check every Jenkins job one time. Returns how many new failures were found."""
    new_failures = 0
    for job in client.get_jobs():
        build = job.get("lastCompletedBuild")
        if not build or build.get("result") != "FAILURE":
            continue  # no build yet, or the last build passed

        name = job["name"]
        number = build["number"]
        url = build["url"]

        if storage.already_seen(conn, name, number):
            continue  # we already sent an alert for this build

        log = client.get_console_log(url)
        problems = analyze(log)
        storage.save_failure(conn, name, number, url, problems)
        send_telegram(build_message(name, number, url, problems))

        print(f"New failure: {name} #{number} -> {len(problems)} problem(s) found")
        new_failures += 1
    return new_failures


def main():
    client = JenkinsClient(config.JENKINS_URL, config.JENKINS_USER, config.JENKINS_TOKEN)
    conn = storage.connect(config.DB_PATH)
    print(f"Deploy Doctor is watching {config.JENKINS_URL} every {config.CHECK_INTERVAL} seconds")

    while True:
        try:
            check_once(client, conn)
        except requests.RequestException as error:
            print("Could not reach Jenkins:", error)
        time.sleep(config.CHECK_INTERVAL)


if __name__ == "__main__":
    main()