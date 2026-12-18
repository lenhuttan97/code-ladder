"""Do va chuan hoa am luong bai video (FFmpeg ebur128 + loudnorm).

- measure_loudness(path) -> Loudness(i_lufs, tp_dbtp) qua ebur128.
- master(src, dst) -> Loudness: hai-pass loudnorm den -14 LUFS, TP <= -1.5 dBTP.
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


def master(src: Path, dst: Path) -> Loudness:
    """Hai-pass loudnorm: pass 1 do gia tri dau vao, pass 2 chuan hoa.

    Ket qua: I ≈ -14 LUFS, true peak <= -1.5 dBTP. Tra ve Loudness cua dst.
    Ngat neu dau vao khong hop le hoac bat buoc trinh bao loi ffmpeg.
    """
    if not src.is_file():
        raise RuntimeError(f"khong tim thay file dau vao: {src}")

    # Pass 1: doc input_i / input_lra / input_tp tu JSON cua loudnorm.
    p1 = _ffmpeg_stderr(
        ["ffmpeg", "-hide_banner", "-i", str(src), "-af",
         "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]
    )
    m = re.search(r"\{[^}]*\}", p1)
    if not m:
        raise RuntimeError(f"loudnorm pass 1 khong tra ve JSON cho {src}")
    data = json.loads(m.group(0))
    measured_i = float(data["input_i"])
    measured_lra = float(data["input_lra"])
    measured_tp = float(data["input_tp"])

    # Xoa dst neu da ton tai: khong do luong file cu (stale) sau pass 2.
    if dst.exists():
        dst.unlink()

    # Pass 2: chuan hoa voi gia tri da doc (giu du lieu am thanh, khong chuyen mono).
    _ffmpeg_stderr(
        ["ffmpeg", "-hide_banner", "-y", "-i", str(src), "-af",
         (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={measured_i}"
          f":measured_LRA={measured_lra}:measured_TP={measured_tp}:linear=true"),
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
