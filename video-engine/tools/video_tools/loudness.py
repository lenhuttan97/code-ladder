"""Do va chuan hoa am luong bai video (FFmpeg ebur128 + loudnorm).

- measure_loudness(path) -> Loudness(i_lufs, tp_dbtp) qua ebur128.
- master(src, dst) -> Loudness: loudnorm tuyen tinh (co limiter truoc neu can) den -14 LUFS, TP <= -1.5 dBTP.
- CLI: `uv run python -m video_tools.loudness master <in> <out>`, thoat 1 neu
  ket qua ngoai -14 +/- 1 hoac TP > -1.5, thoat 2 neu dau vao/dau ra khong hop le
  (khong in traceback).

Moi goi ffmpeg duoc kiem tra ma thoat; neu khong 0, ngat va bao loi voi cuoi
stderr. Truoc pass 2, xoa dst neu da ton tai de khong do luong file cu (stale).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

_NUM = r"[-0-9.]+"


@dataclass
class Loudness:
    i_lufs: float  # luong tich hop (LUFS)
    tp_dbtp: float  # true peak (dBTP)


def _ffmpeg_stderr(args: list[str]) -> str:
    """Chay ffmpeg, tra ve stderr; neu ma thoat khong 0 thi ngat voi RuntimeError."""
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        tail = "\n".join(result.stderr.strip().splitlines()[-5:]) or result.stderr
        raise RuntimeError(
            f"ffmpeg thoat ma {result.returncode} ({args[0]} {args[1]} ...): {tail}"
        )
    return result.stderr


def _parse_ebur128_summary(stderr: str) -> tuple[float | None, float | None]:
    """Lay (I LUFS, true peak dBFS) tu khoi 'Summary:' cua ebur128."""
    i_lufs: float | None = None
    tp: float | None = None
    in_summary = False
    for line in stderr.splitlines():
        if "Summary:" in line:
            in_summary = True
            continue
        if not in_summary:
            continue
        m = re.search(rf"I:\s*({_NUM})\s*LUFS", line)
        if m:
            i_lufs = float(m.group(1))
        m = re.search(rf"Peak:\s*({_NUM})\s*dBFS", line)
        if m:
            tp = float(m.group(1))
    return i_lufs, tp


def measure_loudness(path: Path) -> Loudness:
    """Do luong tich hop va true peak cua file am thanh."""
    if not path.is_file():
        raise RuntimeError(f"khong tim thay file dau vao: {path}")
    stderr = _ffmpeg_stderr(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true",
         "-f", "null", "-"]
    )
    i_lufs, tp = _parse_ebur128_summary(stderr)
    if i_lufs is None or tp is None:
        raise RuntimeError(f"khong doc duoc bao cao am luong cua {path}")
    return Loudness(i_lufs=i_lufs, tp_dbtp=tp)


_LOUDNORM = "loudnorm=I=-14:TP=-1.5:LRA=20"
# Linear gain to -14 LUFS needs peak - loudness <= 12.5 dB (TP -1.5). Stop at 11 dB:
# the AAC encoder adds up to ~0.5 dB of peak after mastering.
_MAX_PLR_DB = 11.0
_LIMIT_PASSES = 6


def _limiter(limit_db: float) -> str:
    """Oversampled limiter chain; alimiter accepts limit only in [0.0625, 1]."""
    limit = min(1.0, max(0.0625, 10 ** (limit_db / 20)))
    return (f"aresample=192000,alimiter=limit={limit:.4f}:level=false:attack=1:release=50,"
            "aresample=48000,")


def _loudnorm_stats(src: Path, pre: str) -> dict:
    stderr = _ffmpeg_stderr(
        ["ffmpeg", "-hide_banner", "-i", str(src), "-af",
         f"{pre}{_LOUDNORM}:print_format=json", "-f", "null", "-"]
    )
    m = re.search(r"\{[^}]*\}", stderr)
    if not m:
        raise RuntimeError(f"loudnorm khong tra ve JSON cho {src}")
    return json.loads(m.group(0))


def _fit_limiter(src: Path) -> tuple[str, dict]:
    """Find the pre-limiter (or none) that leaves room for a linear gain to -14 LUFS.

    SFX transients leave no headroom otherwise; loudnorm then falls back to dynamic
    mode and misses both I and TP. The limiter also lowers I, so lower the ceiling
    by the remaining excess until peak - loudness fits. Returns (filter prefix, stats).
    """
    pre, stats = "", _loudnorm_stats(src, "")
    limit_db = float(stats["input_i"]) + 12.0
    for _ in range(_LIMIT_PASSES):
        excess = float(stats["input_tp"]) - float(stats["input_i"]) - _MAX_PLR_DB
        if excess <= 0:
            break
        pre = _limiter(limit_db)
        stats = _loudnorm_stats(src, pre)
        limit_db -= max(excess, 0.5)
    return pre, stats


def master(src: Path, dst: Path) -> Loudness:
    """Loudnorm tuyen tinh den -14 LUFS sau mot limiter truoc (neu can).

    Do goc, tim limiter vua du headroom, roi pass 2 voi gia tri da do.
    Ket qua: I ≈ -14 LUFS, true peak <= -1.5 dBTP. Tra ve Loudness cua dst.
    Ngat neu dau vao khong hop le hoac bat buoc trinh bao loi ffmpeg.
    """
    if not src.is_file():
        raise RuntimeError(f"khong tim thay file dau vao: {src}")

    pre, data = _fit_limiter(src)
    measured_i = float(data["input_i"])
    measured_lra = float(data["input_lra"])
    measured_tp = float(data["input_tp"])
    measured_thresh = float(data["input_thresh"])

    # Xoa dst neu da ton tai: khong do luong file cu (stale) sau pass 2.
    if dst.exists():
        dst.unlink()

    # Pass 2: chuan hoa voi gia tri da doc (giu du lieu am thanh, khong chuyen mono).
    _ffmpeg_stderr(
        ["ffmpeg", "-hide_banner", "-y", "-i", str(src), "-af",
         (f"{pre}{_LOUDNORM}:measured_I={measured_i}"
          f":measured_LRA={measured_lra}:measured_TP={measured_tp}"
          f":measured_thresh={measured_thresh}:linear=true"),
         "-ar", "48000", "-ac", "2", str(dst)]
    )
    return measure_loudness(dst)


def _ok(loud: Loudness) -> bool:
    return abs(loud.i_lufs - (-14.0)) <= 1.0 and loud.tp_dbtp <= -1.5


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.loudness",
                                     description="Do va chuan hoa am luong video")
    sub = parser.add_subparsers(dest="command")
    p_master = sub.add_parser("master", help="Chuan hoa file am thanh ve -14 LUFS")
    p_master.add_argument("src", help="file dau vao")
    p_master.add_argument("dst", help="file dau ra")
    args = parser.parse_args(argv)

    if args.command == "master":
        try:
            loud = master(Path(args.src), Path(args.dst))
        except RuntimeError as exc:
            print(f"loi: {exc}", file=sys.stderr)
            return 2
        tag = "DAT" if _ok(loud) else "NGUONG"
        print(f"[{tag}] I={loud.i_lufs:.2f} LUFS, TP={loud.tp_dbtp:.2f} dBTP")
        return 0 if _ok(loud) else 1

    parser.error("lenh khong ho tro")
    return 2


if __name__ == "__main__":
    sys.exit(main())
