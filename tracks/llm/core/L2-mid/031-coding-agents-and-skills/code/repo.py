"""Build the sample repository in a temporary folder and run commands in it."""
import atexit
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE = Path(__file__).parent


def git(repo, *args):
    identity = ["-c", "user.name=Code Ladder", "-c", "user.email=codeladder@example.com"]
    done = subprocess.run(["git", *identity, *args], cwd=repo, capture_output=True, text=True, check=True)
    return done.stdout


def make_repo():
    repo = Path(tempfile.mkdtemp(prefix="pricing-"))
    atexit.register(shutil.rmtree, repo, ignore_errors=True)  # removed when the program ends
    for name in ["pricing.py", "test_pricing.py"]:
        shutil.copy(SOURCE / "sample_repo" / name, repo / name)
    shutil.copy(SOURCE / "sample_repo" / "instructions.md", repo / "AGENTS.md")
    skill = repo / ".claude" / "skills" / "fix-bug"
    skill.mkdir(parents=True)
    shutil.copy(SOURCE / "sample_repo" / "skill" / "SKILL.md", skill / "SKILL.md")
    (repo / ".gitignore").write_text("__pycache__/\n")
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "AGENTS.md", ".claude", ".gitignore", "pricing.py", "test_pricing.py")
    git(repo, "commit", "-q", "-m", "initial")
    return repo


def apply(repo, patch):
    git(repo, "apply", str(SOURCE / "patches" / patch))


def tests_pass(repo):
    done = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=repo, capture_output=True, text=True)
    return done.returncode == 0
