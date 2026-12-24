import array
import json
import shutil
import tempfile
import unittest
import wave
from pathlib import Path

from video_tools.build_project import (
    BuildError, align, assemble, find_anchor, instance_scene, line_wav_name, number_words, plan_timeline, render_index,
    resolve_slots, speech_bounds,
)
from video_tools.storyboard import Scene


def _scene(number, type_, voice="", slots=None, sound=None, hold=0.0, duration=8.0):
    return Scene(number=number, title="", type=type_, duration_s=duration, slots=slots or {}, sound=sound or [],
                 voiceover=voice, hold_s=hold)


def _wav(path, seconds, lead=0.0, tail=0.0, rate=48000):
    silent, loud = array.array("h", [0]), array.array("h", [8000, -8000])
    data = silent * int(lead * rate) + loud * int(seconds * rate / 2) + silent * int(tail * rate)
    with wave.open(str(path), "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", ""))
        w.writeframes(data.tobytes())


class TestAlign(unittest.TestCase):
    def test_keeps_script_words_and_takes_heard_times(self):
        heard = [{"text": "Mô", "start": 0.0, "end": 0.2}, {"text": "hình", "start": 0.2, "end": 0.5},
                 {"text": "tô", "start": 0.5, "end": 0.7}, {"text": "ken.", "start": 0.7, "end": 1.0}]
        words, score = align("Mô hình token.", heard, 0.0, 1.0)
        self.assertEqual([w["text"] for w in words], ["Mô", "hình", "token."])
        self.assertAlmostEqual(words[2]["start"], 0.5)
        self.assertAlmostEqual(words[2]["end"], 1.0)
        self.assertAlmostEqual(score, 2 / 3, places=2)

    def test_times_never_go_backwards_when_nothing_was_heard(self):
        words, score = align("một hai ba", [], 2.0, 3.5)
        self.assertEqual((words[0]["start"], words[-1]["end"], score), (2.0, 3.5, 0.0))
        self.assertTrue(all(a["end"] <= b["start"] + 1e-6 for a, b in zip(words, words[1:])))


    def test_digits_match_numbers_written_as_words(self):
        heard = [{"text": "nóng", "start": 0.0, "end": 0.4}, {"text": "25%,", "start": 0.4, "end": 1.4},
                 {"text": "lạnh", "start": 1.4, "end": 1.8}]
        words, score = align("nóng, hai mươi lăm phần trăm, lạnh", heard, 0.0, 1.8)
        self.assertEqual(score, 1.0)
        self.assertAlmostEqual(words[1]["start"], 0.4)
        self.assertAlmostEqual(words[-1]["start"], 1.4)

    def test_a_word_whisper_missed_still_gets_time(self):
        heard = [{"text": "đẹp", "start": 1.0, "end": 1.6}, {"text": "quá", "start": 1.6, "end": 2.0}]
        words, _ = align("Chữ đẹp quá", heard, 1.0, 2.0)
        self.assertTrue(all(w["end"] - w["start"] > 0.05 for w in words), words)
        self.assertEqual(words[-1]["start"], 1.6)

    def test_words_heard_before_the_voice_starts_still_get_time(self):
        heard = [{"text": t, "start": a, "end": b} for t, a, b in
                 [("AI", 12.5, 12.8), ("chỉ", 12.8, 13.0), ("biết", 13.0, 13.16), ("chữ", 13.2, 13.9)]]
        words, _ = align("AI chỉ biết chữ", heard, 13.08, 14.0)
        self.assertTrue(all(w["end"] - w["start"] >= 0.05 for w in words), words)

    def test_number_words(self):
        self.assertEqual([number_words(n) for n in (0, 8, 10, 15, 21, 24, 45, 100, 105, 400, 2017)],
                         ["không", "tám", "mười", "mười lăm", "hai mươi mốt", "hai mươi bốn", "bốn mươi lăm", "một trăm",
                          "một trăm lẻ năm", "bốn trăm", "hai nghìn không trăm mười bảy"])

    def test_wrong_tone_still_matches(self):
        self.assertEqual(align("xác suất", [{"text": "xác", "start": 0, "end": 1}, {"text": "suât", "start": 1, "end": 2}], 0, 2)[1], 1.0)


class TestAnchor(unittest.TestCase):
    WORDS = [{"text": t, "start": float(i), "end": i + 1.0} for i, t in enumerate("Đẹp, nóng rồi lại đẹp.".split())]

    def test_phrase_ignores_case_and_punctuation_and_searches_forward(self):
        self.assertEqual(find_anchor("đẹp", self.WORDS, 0), (0, 1))
        self.assertEqual(find_anchor("đẹp", self.WORDS, 1), (4, 5))

    def test_missing_anchor_is_an_error(self):
        with self.assertRaises(BuildError):
            find_anchor("lạnh", self.WORDS, 0)

    def test_slots_get_seconds_relative_to_the_scene(self):
        scene = _scene(3, "board", slots={"board.layout": "bars", "board.items": [{"t": "a"}, {"t": "b", "at": "nóng"}],
                                          "board.verdict_at": "lại đẹp"})
        out = resolve_slots(scene, self.WORDS, 0.5, {})
        items = json.loads(out["board-items"])
        self.assertNotIn("at", items[0])
        self.assertAlmostEqual(items[1]["at"], 0.4)
        self.assertAlmostEqual(float(out["board-verdict-at"]), 2.4)


class TestScenes(unittest.TestCase):
    SRC = ('<style>.is-wide #board-clip{} .board-t{}</style><div id="root" data-composition-id="board" data-width="1080" '
           'data-height="1920"><div id="board-clip" class="clip" data-start="0" data-duration="8"></div></div>'
           '<script>document.querySelector(\'[data-composition-id="board"]\');vars["board-items"];'
           'window.__timelines["board"] = tl;</script>')

    def test_second_instance_shares_no_id_with_the_first(self):
        out = instance_scene(self.SRC, "board", "board-2", 1920, 1080, 12.5)
        self.assertIn('data-composition-id="board-2"', out)
        self.assertIn('__timelines["board-2"]', out)
        self.assertIn('id="board-2-clip" class="clip" data-start="0" data-duration="12.5"', out)
        self.assertIn('data-width="1920" data-height="1080"', out)
        self.assertNotRegex(out, r"board-(clip|items|t)\b")

    def test_first_instance_keeps_its_names(self):
        out = instance_scene(self.SRC, "board", "board", 1080, 1920, 9)
        self.assertIn('id="board-clip" class="clip" data-start="0" data-duration="9"', out)


class TestTimeline(unittest.TestCase):
    def setUp(self):
        self.p = Path(tempfile.mkdtemp())
        self.scenes = [_scene(1, "hook", "Xin chào"), _scene(2, "intro", slots={"intro.mode": "short"}),
                       _scene(3, "board", "Một hai", hold=2.0), _scene(4, "cta", "Hết rồi")]
        for s, sec in zip([self.scenes[0], self.scenes[2], self.scenes[3]], [2.0, 3.0, 1.0]):
            _wav(self.p / line_wav_name(s.voiceover), sec, lead=0.5, tail=0.4)

    def tearDown(self):
        shutil.rmtree(self.p, ignore_errors=True)

    def test_silence_around_speech_is_found(self):
        a, b = speech_bounds(self.p / line_wav_name("Xin chào"))
        self.assertAlmostEqual(a, 0.5, delta=0.06)
        self.assertAlmostEqual(b, 2.5, delta=0.06)

    def test_scene_is_as_long_as_its_voice(self):
        plan = plan_timeline(self.scenes, self.p)
        hook, intro, board, cta = plan
        self.assertGreaterEqual(hook["voice"], 0.2)
        self.assertAlmostEqual(intro["start"], hook["start"] + hook["dur"], places=3)
        self.assertAlmostEqual(intro["dur"], 1.5)
        self.assertAlmostEqual(board["start"], intro["start"] + 1.2, places=3)
        self.assertGreater(board["dur"], 3.0 + 2.0)
        self.assertGreaterEqual(cta["dur"], 1.0 + 2.5)

    def test_missing_line_recording_is_an_error(self):
        with self.assertRaises(BuildError):
            plan_timeline([_scene(1, "hook", "Chưa thu")], self.p)

    def test_voice_file_puts_each_line_at_its_time(self):
        plan = plan_timeline(self.scenes, self.p)
        assemble(plan, self.p / "voice.wav")
        a, _ = speech_bounds(self.p / "voice.wav")
        self.assertAlmostEqual(a, plan[0]["voice"], delta=0.06)

    def test_index_lists_every_scene_once_and_works_with_xfade(self):
        from video_tools.xfade import _HOST, _MAIN_TL
        plan = plan_timeline(self.scenes, self.p)
        s = render_index(plan, "tiktok", "llm/core", [], [{"id": "w0", "text": "Xin", "start": 0.2, "end": 0.5}])
        self.assertEqual([m.group(1) for m in _HOST.finditer(s)], ["hook", "intro", "board", "cta", "captions"])
        self.assertIn(_MAIN_TL, s)
        self.assertIn('data-track="llm/core"', s)
        self.assertIn('<audio id="intro-sting"', s)

    def test_index_carries_the_level_for_the_theme(self):
        plan = plan_timeline(self.scenes, self.p)
        self.assertIn('data-track="python/core" data-level="L0"', render_index(plan, "youtube", "python/core", [], [], "L0"))
        self.assertNotIn("data-level", render_index(plan, "youtube", "python/core", [], []))

    def test_long_video_has_no_captions_host(self):
        s = render_index(plan_timeline(self.scenes, self.p), "youtube", "llm/core", [], [])
        self.assertNotIn("captions", s)


if __name__ == "__main__":
    unittest.main()
