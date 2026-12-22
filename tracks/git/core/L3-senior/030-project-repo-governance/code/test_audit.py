import shutil
import tempfile
import unittest
from pathlib import Path

from audit import audit


class AuditTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name) / "repo"
        shutil.copytree("template", self.repo)

    def test_template_is_complete(self):
        self.assertEqual(audit(self.repo), [])

    def test_missing_files_are_listed(self):
        (self.repo / "CONTRIBUTING.md").unlink()
        self.assertEqual(audit(self.repo), ["missing CONTRIBUTING.md"])

    def test_hook_must_be_executable(self):
        (self.repo / ".githooks/pre-commit").chmod(0o644)
        self.assertEqual(audit(self.repo), [".githooks/pre-commit is not executable"])

    def test_env_must_be_ignored(self):
        (self.repo / ".gitignore").write_text("__pycache__/\n")
        self.assertEqual(audit(self.repo), [".gitignore does not list .env"])


if __name__ == "__main__":
    unittest.main()
