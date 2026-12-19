import re
import shutil
import tempfile
import unittest
from pathlib import Path

from video_tools.xfade import XfadeError, apply_xfade

INDEX = """<!doctype html>
<html><body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="14">
      <div id="hook" data-composition-id="hook" data-composition-src="hook/hook.html" data-start="0" data-duration="5" data-track-index="1"></div>
      <div id="intro" data-composition-id="intro" data-composition-src="intro/intro.html" data-start="5" data-duration="1.5" data-track-index="1"></div>
      <div id="title" data-composition-id="title" data-composition-src="title/title.html" data-start="6.2" data-duration="4" data-track-index="1" data-variable-values='{"t": "a -> b > c"}'></div>
      <div id="diagram" data-composition-id="diagram" data-composition-src="diagram/diagram.html" data-start="10.2" data-duration="3.8" data-track-index="1"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="_kit/captions.html" data-start="0" data-duration="14" data-track-index="2" data-track-kind="captions"></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="14" data-track-index="10"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
</body></html>
"""

SCENE = """<template><div id="root" data-composition-id="{id}">
  <div id="{id}-clip" class="clip" data-start="0" data-duration="{dur}"></div>
  <script>tl.fromTo(".content-column", {{ scale: 1 }}, {{ scale: 1.035, duration: {dur}, ease: "none" }}, 0);</script>
</div></template>
"""


def _host(s, name):
    return re.search(rf'<div id="{name}"(?:[^>"\']|"[^"]*"|\'[^\']*\')*>', s).group(0)


class TestXfade(unittest.TestCase):
    def setUp(self):
        self.p = Path(tempfile.mkdtemp())
        (self.p / "index.html").write_text(INDEX, encoding="utf-8")
        for name, dur in [("hook", 5), ("intro", 1.5), ("title", 4), ("diagram", 3.8)]:
            (self.p / name).mkdir()
            (self.p / name / f"{name}.html").write_text(SCENE.format(id=name, dur=dur), encoding="utf-8")
        (self.p / "assets").mkdir()
        (self.p / "assets/sfx__transition__whoosh__v1.wav").write_bytes(b"")

    def tearDown(self):
        shutil.rmtree(self.p, ignore_errors=True)

    def _index(self):
        return (self.p / "index.html").read_text(encoding="utf-8")

    def _scene(self, name):
        return (self.p / name / f"{name}.html").read_text(encoding="utf-8")

    def test_outgoing_scene_extends_and_incoming_fades_in(self):
        apply_xfade(self.p)
        s = self._index()
        self.assertIn('data-duration="4.4"', _host(s, "title"))
        self.assertIn('data-duration="4.4"', self._scene("title"))
        self.assertIn("scale: 1.035, duration: 4.4", self._scene("title"))
        self.assertIn('data-start="10.2"', _host(s, "diagram"))
        self.assertIn('tl.fromTo("#diagram", { opacity: 0 }', s)
        self.assertIn('<audio id="cut-diagram" class="clip" src="assets/sfx__transition__whoosh__v1.wav" data-start="10.2"', s)

    def test_intro_overlaps_hook_and_fades_itself(self):
        apply_xfade(self.p)
        s = self._index()
        self.assertIn('data-duration="5.2"', _host(s, "hook"))
        self.assertIn('data-duration="5.2"', self._scene("hook"))
        self.assertNotIn('tl.fromTo("#intro"', s)
        # Scene after the intro already starts under it: the intro is not extended.
        self.assertIn('data-duration="1.5"', _host(s, "intro"))
        self.assertIn('tl.fromTo("#title", { opacity: 0 }', s)

    def test_later_scenes_paint_above_earlier_and_captions_on_top(self):
        apply_xfade(self.p)
        s = self._index()
        z = {n: int(re.search(r"z-index:(\d+)", _host(s, n)).group(1))
             for n in ["hook", "intro", "title", "diagram", "captions"]}
        self.assertLess(z["hook"], z["intro"])
        self.assertLess(z["intro"], z["title"])
        self.assertLess(z["title"], z["diagram"])
        self.assertGreater(z["captions"], z["diagram"])
        self.assertIn("a -> b > c", s)

    def test_second_run_is_refused(self):
        apply_xfade(self.p)
        with self.assertRaises(XfadeError):
            apply_xfade(self.p)

    def test_missing_whoosh_is_refused(self):
        (self.p / "assets/sfx__transition__whoosh__v1.wav").unlink()
        with self.assertRaises(XfadeError):
            apply_xfade(self.p)
        self.assertEqual(self._index(), INDEX)


if __name__ == "__main__":
    unittest.main()
