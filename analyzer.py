import re
import sys

from rules import RULES


def analyze(log_text):
    """Find known problems in a Jenkins console log.

    Returns a list of problems. Each problem has the rule name, the fix,
    and the exact log line where it was found.
    """
    problems = []
    lines = log_text.splitlines()
    for rule in RULES:
        for line in lines:
            if re.search(rule["pattern"], line, re.IGNORECASE):
                problems.append({
                    "name": rule["name"],
                    "fix": rule["fix"],
                    "line": line.strip(),
                })
                break  # one matching line per rule is enough
    return problems


if __name__ == "__main__":
    # Usage: python analyzer.py sample_logs/maven_failure.txt
    if len(sys.argv) != 2:
        print("Usage: python analyzer.py <log file>")
        sys.exit(1)

    with open(sys.argv[1], encoding="utf-8") as f:
        log = f.read()

    found = analyze(log)
    if not found:
        print("No known problem found. Please read the log.")
    for p in found:
        print("Problem :", p["name"])
        print("Line    :", p["line"])
        print("Fix     :", p["fix"])
        print()