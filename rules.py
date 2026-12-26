# Known Jenkins build errors.
# Each rule has: a short name, a text pattern to search for in the log, and how to fix it.
RULES = [
    {
        "name": "Maven dependency not found",
        "pattern": r"Could not resolve dependencies",
        "fix": "Check the dependency name and version in pom.xml, and check access to Maven Central or Nexus.",
    },
    {
        "name": "Java compilation error",
        "pattern": r"COMPILATION ERROR",
        "fix": "Open the lines marked [ERROR] above it and fix the Java code.",
    },
    {
        "name": "Unit tests failed",
        "pattern": r"There are test failures",
        "fix": "Open target/surefire-reports to see which test failed and why.",
    },
    {
        "name": "Port already in use",
        "pattern": r"Address already in use",
        "fix": "Another app is using the port. Stop it (sudo lsof -i :PORT) or change the port.",
    },
    {
        "name": "Permission denied",
        "pattern": r"Permission denied",
        "fix": "Check file permissions (chmod +x) or which user runs the job (jenkins user).",
    },
    {
        "name": "Command not found",
        "pattern": r"command not found|is not recognized as an internal or external command",
        "fix": "The tool is not installed on the agent or not in PATH. Install it or add it in Jenkins Tools.",
    },
    {
        "name": "Out of memory",
        "pattern": r"java\.lang\.OutOfMemoryError",
        "fix": "Give the build more memory (-Xmx, MAVEN_OPTS) or use a bigger agent.",
    },
    {
        "name": "Disk full",
        "pattern": r"No space left on device",
        "fix": "Delete old builds and workspaces, and run docker system prune.",
    },
    {
        "name": "Docker daemon not running",
        "pattern": r"Cannot connect to the Docker daemon",
        "fix": "Start Docker (sudo systemctl start docker) and add jenkins user to the docker group.",
    },
    {
        "name": "Git authentication failed",
        "pattern": r"Authentication failed",
        "fix": "Check the Git credentials in Jenkins. GitHub needs a personal access token, not a password.",
    },
]