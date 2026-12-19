import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from video_tools.loudness import Loudness, master, measure_loudness


def _write_sine(tmp: Path, name: str, volume_db: float) -> Path:
    src = tmp / name
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
            f"sine=f=440:d=5,volume={volume_db}dB",
            "-ar", "48000", "-ac", "2", str(src),
        ],
        capture_output=True,
        check=True,
    )
    return src


class TestLoudness(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_master_hits_target(self):
        # input: sine 440 Hz, 5s, khoang -30 LUFS
        src = _write_sine(self.tmp, "in.wav", -27)
        dst = self.tmp / "out.wav"
        loud = master(src, dst)
        self.assertTrue(dst.exists())
        self.assertIsInstance(loud, Loudness)
        self.assertAlmostEqual(loud.i_lufs, -14.0, delta=1.0,
                               msg=f"i_lufs={loud.i_lufs} khong gan -14")
        self.assertLessEqual(loud.tp_dbtp, -1.5,
                             msg=f"true peak={loud.tp_dbtp} qua -1.5 dBTP")

    def test_measure_reports_peak(self):
        src = _write_sine(self.tmp, "in.wav", -20)
        loud = measure_loudness(src)
        self.assertIsInstance(loud.i_lufs, float)
        self.assertIsInstance(loud.tp_dbtp, float)

    def test_master_missing_input_fails(self):
        dst = self.tmp / "out.wav"
        with self.assertRaises(RuntimeError):
            master(self.tmp / "khong-ton-tai.wav", dst)
        self.assertFalse(dst.exists(), "dst khong duoc duoc tao neu pass 1 that bai")

    def test_master_non_audio_input_fails(self):
        not_audio = self.tmp / "not-audio.txt"
        not_audio.write_text("day khong phai file am thanh", encoding="utf-8")
        dst = self.tmp / "out.wav"
        with self.assertRaises(RuntimeError):
            master(not_audio, dst)
        self.assertFalse(dst.exists(), "dst khong duoc duoc tao neu dau vao khong hop le")


if __name__ == "__main__":
    unittest.main()
