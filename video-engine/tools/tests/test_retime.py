import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from video_tools.retime import retime

# hook 0-5 (words 0.3-3.0), intro 5-8.6 (no words), title 8.6-18.6 (words 9.0-12.0)
INDEX = """<html><body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="18.6">
      <div id="hook" data-composition-id="hook" data-composition-src="hook/hook.html" data-start="0" data-duration="5"></div>
      <div id="intro" data-composition-id="intro" data-composition-src="intro/intro.html" data-start="5" data-duration="3.6"></div>
      <div id="title" data-composition-id="title" data-composition-src="title/title.html" data-start="8.6" data-duration="10"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="_kit/captions.html" data-start="0" data-duration="18.6" data-track-kind="captions" data-variable-values='{CAPS}'></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="18.6" data-track-index="10" data-volume="1"></audio>
      <audio id="intro-sting" class="clip" src="assets/sting.wav" data-start="6.44" data-duration="2" data-track-index="11"></audio>
      <audio id="pop" class="clip" src="assets/pop.wav" data-start="10.0" data-duration="0.3" data-track-index="12"></audio>
    </div>
</body></html>
"""
WORDS = [
    {"id": "w0", "text": "Xin", "start": 0.3, "end": 1.0},
    {"id": "w1", "text": "chào.", "start": 2.0, "end": 3.0},
    {"id": "w2", "text": "HashMap", "start": 9.0, "end": 10.0},
    {"id": "w3", "text": "đây.", "start": 11.0, "end": 12.0},
]


def _host(s, name):
    return re.search(rf'<div id="{name}"(?:[^>"\']|"[^"]*"|\'[^\']*\')*>', s).group(0)


def _attr(tag, name):
    return float(re.search(rf' {name}="([0-9.]+)"', tag).group(1))


class TestRetime(unittest.TestCase):
    def setUp(self):
        self.p = Path(tempfile.mkdtemp())
        caps = json.dumps({"captions": json.dumps(WORDS)})
        (self.p / "index.html").write_text(INDEX.replace("{CAPS}", caps), encoding="utf-8")
        for name, dur in [("hook", 5), ("intro", 3.6), ("title", 10)]:
            (self.p / name).mkdir()
            (self.p / name / f"{name}.html").write_text(
                f'<div id="{name}-clip" class="clip" data-start="0" data-duration="{dur}"></div>', encoding="utf-8")
        (self.p / "assets").mkdir()
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "sine=f=300:d=18.6",
                        "-ar", "48000", str(self.p / "assets/voice.wav")], check=True)

    def tearDown(self):
        shutil.rmtree(self.p, ignore_errors=True)

    def test_scene_lasts_its_voice_plus_tail(self):
        retime(self.p, tail=0.8, last_tail=1.0)
        s = (self.p / "index.html").read_text(encoding="utf-8")
        # hook: last word ends 3.0 -> 3.8; intro unchanged 3.6 from 3.8
        self.assertEqual((_attr(_host(s, "hook"), "data-start"), _attr(_host(s, "hook"), "data-duration")), (0, 3.8))
        self.assertEqual((_attr(_host(s, "intro"), "data-start"), _attr(_host(s, "intro"), "data-duration")), (3.8, 3.6))
        # title starts under the intro exit (0.3 s), lasts 12.0-8.6 + 1.0 = 4.4
        self.assertEqual((_attr(_host(s, "title"), "data-start"), _attr(_host(s, "title"), "data-duration")), (7.1, 4.4))
        self.assertIn('data-duration="4.4"', (self.p / "title/title.html").read_text(encoding="utf-8"))
        self.assertEqual(_attr(_host(s, "root"), "data-duration"), 11.5)

    def test_words_and_sounds_move_with_their_scene(self):
        retime(self.p, tail=0.8, last_tail=1.0)
        s = (self.p / "index.html").read_text(encoding="utf-8")
        words = json.loads((self.p / "assets/words-retimed.json").read_text(encoding="utf-8"))
        self.assertEqual([(w["start"], w["end"]) for w in words], [(0.3, 1.0), (2.0, 3.0), (7.5, 8.5), (9.5, 10.5)])
        self.assertIn("HashMap", _host(s, "captions"))
        self.assertIn('"start\\": 7.5', _host(s, "captions"))
        self.assertIn('id="intro-sting" class="clip" src="assets/sting.wav" data-start="5.24"', s)
        self.assertIn('id="pop" class="clip" src="assets/pop.wav" data-start="8.5"', s)

    def test_voice_is_recut_to_the_new_length(self):
        retime(self.p, tail=0.8, last_tail=1.0)
        s = (self.p / "index.html").read_text(encoding="utf-8")
        self.assertIn('src="assets/voice-retimed.wav" data-start="0" data-duration="11.5"', s)
        dur = float(subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
             str(self.p / "assets/voice-retimed.wav")], capture_output=True, text=True, check=True).stdout)
        self.assertAlmostEqual(dur, 11.5, delta=0.05)


if __name__ == "__main__":
    unittest.main()
