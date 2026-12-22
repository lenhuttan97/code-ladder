"""Check that a repository has the agreed files, and that they agree with each other."""
import json
import re
import subprocess
import sys
from pathlib import Path


def audit(root):
    root = Path(root)
    problems = []

    def read(name):
        path = root / name
        if not path.is_file():
            problems.append(f"missing {name}")
            return ""
        return path.read_text(encoding="utf-8")

    contributing = read("CONTRIBUTING.md")
    if contributing and "core.hooksPath" not in contributing:
        problems.append("CONTRIBUTING.md does not say how to turn the hooks on")
    if ".env" not in read(".gitignore").splitlines():
        problems.append(".gitignore does not list .env")
    if "/.github/" not in read(".github/CODEOWNERS"):
        problems.append("nobody owns .github")

    workflow = read(".github/workflows/ci.yml")
    jobs = set(re.findall(r"^  ([\w-]+):$", workflow.partition("\njobs:\n")[2], re.M))
    if workflow and "pull_request" not in workflow:
        problems.append("ci.yml does not run on pull requests")
    ruleset = json.loads(read(".github/ruleset.json") or '{"rules": []}')
    for rule in ruleset["rules"]:
        if rule["type"] == "required_status_checks":
            for check in rule["parameters"]["required_status_checks"]:
                if check["context"] not in jobs:
                    problems.append(f"required check '{check['context']}' is not a job in ci.yml")

    for hook in (root / ".githooks").glob("*"):
        if not hook.stat().st_mode & 0o100:
            problems.append(f"{hook.relative_to(root)} is not executable")
    if (root / ".git").exists():
        tracked = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True, check=True).stdout
        problems += [f"{name} is tracked by Git" for name in tracked.splitlines() if Path(name).name == ".env"]
    return problems


if __name__ == "__main__" and len(sys.argv) > 1:
    found = audit(sys.argv[1])
    print("\n".join(found) if found else "ok")
    sys.exit(1 if found else 0)
