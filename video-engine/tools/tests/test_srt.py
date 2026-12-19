import json
import shutil
import tempfile
import unittest
from pathlib import Path

from video_tools.srt import build_cues, main, to_srt, words_from_file


def _w(text, start, end):
    return {"text": text, "start": start, "end": end}


class TestBuildCues(unittest.TestCase):
    def test_sentence_end_closes_cue(self):
        words = [_w("Xin", 0, 0.3), _w("chào.", 0.3, 0.6), _w("Hôm", 0.7, 0.9), _w("nay", 0.9, 1.2)]
        cues = build_cues(words)
        self.assertEqual([c.text for c in cues], ["Xin chào.", "Hôm nay"])
        self.assertEqual((cues[0].start, cues[0].end), (0, 0.6))

    def test_long_pause_closes_cue(self):
        words = [_w("một", 0, 0.3), _w("hai", 1.5, 1.8)]
        self.assertEqual([c.text for c in build_cues(words)], ["một", "hai"])

    def test_cue_never_exceeds_max_chars(self):
        words = [_w(f"từ{i}", i * 0.3, i * 0.3 + 0.25) for i in range(30)]
        cues = build_cues(words, max_chars=42)
        self.assertGreater(len(cues), 1)
        self.assertTrue(all(len(c.text) <= 42 for c in cues))
        self.assertEqual(" ".join(c.text for c in cues), " ".join(w["text"] for w in words))


class TestToSrt(unittest.TestCase):
    def test_srt_format(self):
        cues = build_cues([_w("Xin", 0, 0.3), _w("chào.", 0.3, 61.25)])
        self.assertEqual(to_srt(cues), "1\n00:00:00,000 --> 00:01:01,250\nXin chào.\n")


class TestFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_reads_captions_from_hyperframes_index(self):
        words = [{"id": "w0", "text": "Bỏ", "start": 0.25, "end": 0.4}]
        values = json.dumps({"captions": json.dumps(words)})
        index = self.tmp / "index.html"
        index.write_text(
            f"<div id=\"captions\" data-composition-id=\"captions\" data-variable-values='{values}'></div>",
            encoding="utf-8",
        )
        self.assertEqual(words_from_file(index), words)

    def test_cli_writes_srt(self):
        src = self.tmp / "words.json"
        src.write_text(json.dumps([_w("Chào.", 0, 0.5)]), encoding="utf-8")
        dst = self.tmp / "out.srt"
        self.assertEqual(main([str(src), str(dst)]), 0)
        self.assertEqual(dst.read_text(encoding="utf-8"), "1\n00:00:00,000 --> 00:00:00,500\nChào.\n")


if __name__ == "__main__":
    unittest.main()
