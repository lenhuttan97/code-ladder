import json
import subprocess
import unittest
from pathlib import Path

from video_tools.library import validate_index, Issue

FIXTURES = Path(__file__).resolve().parent / "fixtures"
LIBRARY_ROOT = FIXTURES / "library"


def index(assets):
    return {"version": 1, "assets": assets}


def asset(**kw):
    base = {
        "id": "sfx__ui__click__v1",
        "type": "sfx",
        "subtype": "ui",
        "tags": ["click"],
        "file": "sfx/sfx__ui__click__v1.wav",
        "license": "CC0-1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "source": "kenney.nl",
        "source_url": "https://kenney.nl/assets/interface-sounds",
        "attribution_required": False,
        "attribution_text": "",
        "monetized_ok": True,
        "offline_ok": True,
        "first_used_lesson": None,
        "last_verified": "2026-12-18",
        "status": "active",
        "peak_dbfs": -3.0,
        "duration_s": 1.0,
    }
    base.update(kw)
    return base


class TestLibrary(unittest.TestCase):
    def test_bad_id_format(self):
        issues = validate_index(
            index([asset(id="bad id", file="sfx/bad_id.wav")]), LIBRARY_ROOT
        )
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("bad_id_format"), 1)

    def test_duplicate_id(self):
        a = asset()
        issues = validate_index(index([a, dict(a, id="sfx__ui__click__v1")]), LIBRARY_ROOT)
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("duplicate_id"), 1)

    def test_id_file_mismatch(self):
        issues = validate_index(
            index([asset(id="sfx__ui__click__v1", file="sfx/sfx__ui__pop__v1.wav")]),
            LIBRARY_ROOT,
        )
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("id_file_mismatch"), 1)

    def test_missing_field(self):
        a = asset()
        del a["license"]
        issues = validate_index(index([a]), LIBRARY_ROOT)
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("missing_field"), 1)

    def test_file_missing(self):
        issues = validate_index(index([asset(file="sfx/does-not-exist.wav")]), LIBRARY_ROOT)
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("file_missing"), 1)

    def test_attribution_without_credit(self):
        a = asset(attribution_required=True, attribution_text="Credit me")
        issues = validate_index(index([a]), LIBRARY_ROOT)
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("attribution_without_credit"), 1)

    def test_valid_index(self):
        # file exists under library_root, khong im
        (LIBRARY_ROOT / "sfx").mkdir(parents=True, exist_ok=True)
        wav = LIBRARY_ROOT / "sfx" / "sfx__ui__click__v1.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "sine=f=440:d=0.5,volume=3",
             "-ar", "48000", "-ac", "1", str(wav)],
            capture_output=True,
        )
        issues = validate_index(index([asset()]), LIBRARY_ROOT)
        self.assertEqual(issues, [])

    def test_silent_sfx_fails(self):
        # SFX im (peak < -12 dBFS) -> loi silent_sfx, index bi loi
        issues = validate_index(
            index([asset(id="sfx__system__silent__v1", type="sfx", file="sfx/sfx__system__silent__v1.wav",
                         peak_dbfs=-40.0, duration_s=1.0)]),
            LIBRARY_ROOT,
        )
        codes = [i.code for i in issues]
        self.assertEqual(codes.count("silent_sfx"), 1)
        self.assertTrue(any(i.level == "error" for i in issues if i.code == "silent_sfx"))


if __name__ == "__main__":
    unittest.main()
