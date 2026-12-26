from analyzer import analyze


def read(name):
    with open(f"sample_logs/{name}", encoding="utf-8") as f:
        return f.read()


def test_maven_dependency_error():
    problems = analyze(read("maven_failure.txt"))
    assert [p["name"] for p in problems] == ["Maven dependency not found"]
    assert "Could not resolve dependencies" in problems[0]["line"]


def test_port_in_use():
    problems = analyze(read("port_in_use.txt"))
    assert problems[0]["name"] == "Port already in use"


def test_two_problems_in_one_log():
    names = [p["name"] for p in analyze(read("docker_and_disk.txt"))]
    assert "Docker daemon not running" in names
    assert "Disk full" in names


def test_unknown_error_returns_empty_list():
    assert analyze(read("unknown_error.txt")) == []


def test_search_ignores_upper_and_lower_case():
    problems = analyze("error: PERMISSION DENIED while writing file")
    assert problems[0]["name"] == "Permission denied"