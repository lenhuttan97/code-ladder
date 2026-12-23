import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from video_tools.scaffold import scaffold, ScaffoldError

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def _make_repo_with_lesson(tmp: Path, track: str, slug: str) -> Path:
    """Tạo repo tạm có tracks/<track>/L0-basics/<slug>/lesson.md."""
    repo = tmp / "repo"
    lesson = repo / "tracks" / track / "L0-basics" / slug
    lesson.mkdir(parents=True)
    (lesson / "lesson.md").write_text("---\nlevel: L0\n---\n# Bai hoc\n", encoding="utf-8")
    return repo


class TestScaffold(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_scaffold_nested_track(self):
        repo = _make_repo_with_lesson(self.tmp, "java/core", "000-what-is-java")
        out = scaffold("java/core", "000-what-is-java", "tiktok", repo)
        self.assertEqual(out, repo / "video-engine" / "productions" / "java" / "core" / "000-what-is-java")
        text = (out / "STORYBOARD-tiktok.md").read_text(encoding="utf-8")
        self.assertIn("tracks/java/core/L0-basics/000-what-is-java/lesson.md", text)

    def test_scaffold_creates_layout(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        out = scaffold("java", "001-hello-world", "tiktok", repo)
        self.assertEqual(out, repo / "video-engine" / "productions" / "java" / "001-hello-world")
        self.assertTrue((out / "STORYBOARD-tiktok.md").exists())
        text = (out / "STORYBOARD-tiktok.md").read_text(encoding="utf-8")
        self.assertIn("tracks/java/L0-basics/001-hello-world/lesson.md", text)
        fmt = out / "tiktok"
        self.assertTrue(fmt.is_dir())
        self.assertTrue((fmt / "_kit" / "kit.css").exists())
        self.assertTrue((fmt / "_kit" / "transitions.js").exists())
        # moi thu muc cac cua scenes/hyperframes duoc chep (tru _kit va gallery)
        for scene in ("title", "hook", "analogy", "diagram", "summary", "cta"):
            self.assertTrue((fmt / scene / f"{scene}.html").exists(),
                            f"thieu cua scene {scene}")
        # font duoc chep vao assets/fonts
        self.assertTrue((fmt / "assets" / "fonts" / "Inter-VF.ttf").exists())
        self.assertTrue((fmt / "assets" / "fonts" / "JetBrainsMono-VF.ttf").exists())
        # KHONG chep gallery
        self.assertFalse((fmt / "gallery").exists())

    def test_scaffold_refuses_overwrite(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        scaffold("java", "001-hello-world", "tiktok", repo)
        with self.assertRaises(ScaffoldError):
            scaffold("java", "001-hello-world", "tiktok", repo)

    def test_scaffold_second_format_keeps_the_first(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        out = scaffold("java", "001-hello-world", "tiktok", repo)
        (out / "STORYBOARD-youtube.md").write_text("da viet", encoding="utf-8")
        scaffold("java", "001-hello-world", "youtube", repo)
        self.assertTrue((out / "tiktok" / "index.html").exists())
        self.assertTrue((out / "youtube" / "index.html").exists())
        self.assertEqual((out / "STORYBOARD-youtube.md").read_text(encoding="utf-8"), "da viet")

    def test_scaffold_unknown_lesson(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        with self.assertRaises(ScaffoldError):
            scaffold("java", "khong-co-bai-nay", "tiktok", repo)

    def test_scaffold_creates_project_files(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        out = scaffold("java", "001-hello-world", "tiktok", repo)
        fmt = out / "tiktok"
        self.assertTrue((fmt / "index.html").exists(), "thieu index.html")
        self.assertTrue((fmt / "hyperframes.json").exists(), "thieu hyperframes.json")
        self.assertTrue((fmt / "package.json").exists(), "thieu package.json")
        self.assertTrue((fmt / "meta.json").exists(), "thieu meta.json")
        html = (fmt / "index.html").read_text(encoding="utf-8")
        self.assertIn('width="1080"', html)
        self.assertIn('height="1920"', html)

    def test_scaffold_youtube_project_size(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        fmt = scaffold("java", "001-hello-world", "youtube", repo) / "youtube"
        html = (fmt / "index.html").read_text(encoding="utf-8")
        self.assertIn('width="1920"', html)
        self.assertIn('height="1080"', html)
        self.assertIn('data-resolution="landscape"', html)

    def test_scaffold_rejects_unknown_fmt(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        with self.assertRaises(ScaffoldError):
            scaffold("java", "001-hello-world", "dvd", repo)

    def test_scaffold_nested_track(self):
        # nhanh gom nhom: tracks/java/core/L0-basics/<slug>/lesson.md
        repo = self.tmp / "repo"
        lesson = repo / "tracks" / "java" / "core" / "L0-basics" / "000-what-is-java"
        lesson.mkdir(parents=True)
        (lesson / "lesson.md").write_text("---\nlevel: L0\n---\n# Bai hoc\n", encoding="utf-8")
        out = scaffold("java/core", "000-what-is-java", "tiktok", repo)
        self.assertEqual(out, repo / "video-engine" / "productions" / "java" / "core" / "000-what-is-java")
        self.assertTrue((out / "STORYBOARD-tiktok.md").exists())
        text = (out / "STORYBOARD-tiktok.md").read_text(encoding="utf-8")
        self.assertIn("tracks/java/core/L0-basics/000-what-is-java/lesson.md", text)

    def test_scaffold_cli_creates_project(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        out_dir = repo / "video-engine" / "productions" / "java" / "001-hello-world"
        result = subprocess.run(
            [
                "uv", "run", "python", "-m", "video_tools.scaffold",
                "java", "001-hello-world", "tiktok", str(repo),
            ],
            cwd=str(Path(__file__).resolve().parents[1]),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((out_dir / "STORYBOARD-tiktok.md").exists())
        self.assertTrue((out_dir / "tiktok" / "index.html").exists())
        self.assertIn(f"da scaffold: {out_dir}", result.stdout)

    def test_scaffold_cli_missing_lesson_fails(self):
        repo = _make_repo_with_lesson(self.tmp, "java", "001-hello-world")
        result = subprocess.run(
            [
                "uv", "run", "python", "-m", "video_tools.scaffold",
                "java", "khong-co-bai", "tiktok", str(repo),
            ],
            cwd=str(Path(__file__).resolve().parents[1]),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("khong tim thay lesson.md", result.stderr)
