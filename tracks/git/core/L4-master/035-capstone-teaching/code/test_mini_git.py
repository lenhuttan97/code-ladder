import subprocess
import tempfile
import unittest
from pathlib import Path

from mini_git import MiniGit


class MiniGitTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.repo = MiniGit(self.folder, clock=lambda: 1_772_350_000)
        self.repo.init()

    def git(self, *arguments):
        return subprocess.run(["git", *arguments], cwd=self.folder, check=True,
                              capture_output=True, text=True).stdout.strip()

    def test_tree_id_matches_real_git(self):
        # "a.txt" and the folder "a" check the special sort order of trees.
        (self.folder / "a").mkdir()
        (self.folder / "a" / "x").write_text("1")
        (self.folder / "a.txt").write_text("2")
        self.repo.commit("one")
        ours = self.git("rev-parse", "HEAD^{tree}")
        self.git("add", ".")
        self.assertEqual(self.git("write-tree"), ours)

    def test_log_follows_parents(self):
        (self.folder / "x").write_text("1")
        self.repo.commit("one")
        (self.folder / "x").write_text("2")
        self.repo.commit("two")
        self.assertEqual([message for _, message in self.repo.log()], ["two", "one"])

    def test_empty_repository_has_no_log(self):
        self.assertEqual(list(self.repo.log()), [])


unittest.main()
