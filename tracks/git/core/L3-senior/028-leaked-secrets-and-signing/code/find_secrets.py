"""Look for well-known secret shapes in every version of every file."""
import re
import subprocess
import sys

PATTERNS = {
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "password in URL": r"\w+://[^/\s:]+:[^@\s]{4,}@",
}


def scan(repository="."):
    log = subprocess.run(
        ["git", "-C", repository, "log", "--all", "-p", "--format=commit %h", "--unified=0"],
        capture_output=True, text=True, errors="replace", check=True,
    ).stdout
    commit, path, findings = "", "", []
    for line in log.splitlines():
        if line.startswith("commit "):
            commit = line.removeprefix("commit ")
        elif line.startswith("+++ b/"):
            path = line.removeprefix("+++ b/")
        elif line.startswith("+"):
            findings += [(commit, path, name) for name, pattern in PATTERNS.items() if re.search(pattern, line)]
    return findings


if __name__ == "__main__" and len(sys.argv) > 1:
    findings = scan(sys.argv[1])
    for commit, path, name in findings:
        print(f"{path}: {name}")
    sys.exit(1 if findings else 0)
