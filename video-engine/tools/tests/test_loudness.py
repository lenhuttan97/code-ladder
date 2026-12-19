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

    def test_master_hits_target_with_loud_transients(self):
        # Quiet bed with short near-0 dBFS bursts, like voice + SFX pops: no headroom
        # for a plain linear gain, which made loudnorm fall back to dynamic mode.
        src = self.tmp / "transients.wav"
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                "aevalsrc=0.9*sin(2*PI*1000*t)*lt(mod(t\\,1)\\,0.02)"
                "+0.05*sin(2*PI*220*t):s=48000:d=8",
                "-ac", "2", str(src),
            ],
            capture_output=True,
            check=True,
        )
        dst = self.tmp / "out.wav"
        loud = master(src, dst)
        self.assertAlmostEqual(loud.i_lufs, -14.0, delta=1.0,
                               msg=f"i_lufs={loud.i_lufs} khong gan -14")
        self.assertLessEqual(loud.tp_dbtp, -1.5,
                             msg=f"true peak={loud.tp_dbtp} qua -1.5 dBTP")

    def test_master_leaves_codec_headroom_for_aac(self):
        # Peak - loudness about 12 dB: linear gain alone fits -1.5 dBTP, but the AAC
        # encoder adds up to ~0.5 dB of peak (seen on a real mix: -1.30 dBTP).
        src = self.tmp / "near-limit.wav"
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-f", "lavfi", "-i", "anoisesrc=c=pink:a=0.1:s=48000:d=8:seed=7",
                "-f", "lavfi", "-i",
                "aevalsrc=0.06*sin(2*PI*3000*t)*lt(mod(t\\,1)\\,0.01):s=48000:d=8",
                "-filter_complex", "amix=inputs=2:normalize=0", "-ac", "2", str(src),
            ],
            capture_output=True,
            check=True,
        )
        loud = master(src, self.tmp / "out.m4a")
        self.assertAlmostEqual(loud.i_lufs, -14.0, delta=1.0)
        self.assertLessEqual(loud.tp_dbtp, -2.0,
                             msg=f"true peak={loud.tp_dbtp}: khong du 0.5 dB cho codec")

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
