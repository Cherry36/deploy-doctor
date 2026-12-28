# Deploy Doctor

When a Jenkins build fails, Deploy Doctor reads the console log, finds the cause and sends the problem and the fix to my phone on Telegram.

I built this because [while practising Jenkins I spent a lot of time scrolling long logs to find the same few errors].

## How it works

1. Every 30 seconds, `watcher.py` checks the Jenkins REST API for the last build of every job.
2. If a build failed and is new, it downloads the console log.
3. `analyzer.py` matches the log against 10 rules (Maven, port in use, permission denied, out of memory, disk full, Docker, Git and more).
4. The result is saved in SQLite, so the same build never alerts twice.
5. `notifier.py` sends the problem, the error line and the fix to Telegram.
6. `dashboard.py` (Flask) shows the failure history in the browser.

## Screenshots

| Telegram alert | Dashboard |
| --- | --- |
| ![Telegram alert](screenshots/telegram.png) | ![Dashboard](screenshots/dashboard.png) |

| Failed Jenkins build | Tests |
| --- | --- |
| ![Jenkins](screenshots/jenkins.png) | ![Tests](screenshots/tests.png) |

## Tools

Python, Jenkins REST API, requests, SQLite, Flask, Telegram Bot API, python-dotenv, pytest, Git

## Run it

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements-dev.txt
copy .env.example .env      (then fill in your values)
python get_chat_id.py       (finds your Telegram chat ID)
pytest -v
python watcher.py           (terminal 1)
python dashboard.py         (terminal 2, open http://localhost:5000)
```

## What I learned

- Jenkins API returned 401 because my Jenkins username was "Cherry", not "charan". I checked the token length and the user page to find the problem.
- Keeping secrets in a .env file and out of Git.
- Writing tests with a fake Jenkins class, so tests run without a real Jenkins server.