"""Kiểm tra khung video render: khung trắng, tỷ lệ phủ nội dung trong vùng an toàn,
và các đoạn đứng yên (still run). Chỉ dùng stdlib.

Vùng an toàn TikTok 9:16 (1080×1920, theo docs/video-style.md):
  y 288–1248, x 120–888; dưới y 840 thì x tối đa 780.
Vùng nội dung YouTube 16:9 (1920×1080): x 160–1760, y 90–885; dưới đó là dải phụ đề.

Quy tắc báo lỗi (spec §1):
- hoặc khung 0 trắng, hoặc bất kỳ khung nào trắng, hoặc
- coverage < nguong (9:16: 0.60, 16:9: 0.40) trong một đoạn chạy dài hơn max_still_s giay.
Con "trang" xac dinh theo mau nen khung (mode cua histogram), khong hard-coded den.
Con "chay im" xac dinh boi ty le pixel co |a-b| > 24 >= 0.0005 (0.05%); doan im la
cac mau kep nhau khong thay doi, chieu dai dem tu giay truoc mau giong dau tien.
Dong chu phu duoc loai khoi ca hai kiem tra (still va coverage).
"""

from __future__ import annotations

import argparse
import multiprocessing
import os
import statistics
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class FrameStats:
    blank: bool
    coverage: float

# Tile grid: (columns, rows) for each format. (khong tinh dong chu)
_GRID = {"tiktok": (6, 10), "youtube": (10, 6)}
# Cell counts as covered when >= 2% of its pixels differ from bg by > 24.
_CELL_COVERED_FRAC = 0.02
_CHANGED_DIFF = 24
_CHANGED_FRACTION = 0.0005  # 0.05% pixel phai khac -> khung da thay doi
_BLANK_FRAC = 0.99
# 16:9 scenes set text beside a picture, with more open ground than a full 9:16 column.
_COVERAGE_THRESHOLD = {"tiktok": 0.60, "youtube": 0.40}


def _safe_zone(width: int, height: int, fmt: str = "tiktok"):
    """Tra ve danh sach (y0, y1, x0, x1) cua vung an toan da loai dong chu.

    Bo cro 9:16 moi (Q duyen): noi dung y 240-1380, x 120-960; dong chu phu
    y 1400-1520 duoc loai ngoai vung (ngoai khoi vung tra ve).
    """
    if (width, height) == (1080, 1920):
        return [(240, 1380, 120, 960)]
    if (width, height) == (1920, 1080):
        bottom = int(height * 0.82)  # loai duoi 18%
        return [(90, bottom, 160, 1760)]  # khung noi dung .is-wide, khong tinh le
    # Khac: toan khung.
    return [(0, height, 0, width)]


def _in_zones(y: int, x: int, zones) -> bool:
    return any(y0 <= y < y1 and x0 <= x < x1 for y0, y1, x0, x1 in zones)


def _grid_for(fmt: str):
    return _GRID.get(fmt, (6, 10))


def histogram_mode(gray: bytes, width: int, height: int) -> int:
    """Mau xam xuat hien nhieu nhat (mode) cua khung — dung lam nen mac dinh."""
    counts = [0] * 256
    for px in gray:
        counts[px] += 1
    best = 0
    for value in range(1, 256):
        if counts[value] > counts[best]:
            best = value
    return best


def row_backgrounds(gray: bytes, width: int, height: int) -> list[int]:
    """Nen cua tung hang pixel, do o hai mep khung (ngoai cot noi dung).

    Mode cua ca khung khong dung duoc: the lon dong mau chiem nhieu pixel nhat se bi coi la nen.
    """
    near, far = max(1, width // 135), max(2, width // 14)
    backgrounds = []
    for y in range(height):
        row = gray[y * width:(y + 1) * width]
        backgrounds.append(int(statistics.median(row[near:far] + row[width - far:width - near])))
    return backgrounds


def measure(gray: bytes, width: int, height: int, bg: int, fmt: str = "tiktok",
            row_bg: list[int] | None = None) -> FrameStats:
    """Doc mot khung xam co nen da biet (bg; row_bg: nen rieng tung hang cho coverage).

    - blank: True khi >= 99% pixel trong +/-6 cua bg.
    - coverage: cell coverage (6x10 tiktok / 10x6 youtube). Mot cell duoc dem
      khi >= 2% pixel cua no khac bg hon 24. coverage = so cell dem / tong so cell.
    Dong chu phu duoc loai khoi vung kiem tra.
    """
    total = width * height
    zones = _safe_zone(width, height, fmt)

    within_bg = 0
    for px in gray:
        if abs(px - bg) <= 6:
            within_bg += 1
    blank = (within_bg / total) >= _BLANK_FRAC if total else True

    # Cell coverage.
    cols, rows = _grid_for(fmt)
    if zones:
        zy0, zy1, zx0, zx1 = zones[0]
        # Neu co nhieu vung (tiktok), gom chung lai thanh mot chu nhat lon nhat chua chung.
        all_y0 = min(z[0] for z in zones)
        all_y1 = max(z[1] for z in zones)
        all_x0 = min(z[2] for z in zones)
        all_x1 = max(z[3] for z in zones)
    else:
        all_y0, all_y1, all_x0, all_x1 = 0, height, 0, width

    cell_w = max(1, (all_x1 - all_x0) // cols)
    cell_h = max(1, (all_y1 - all_y0) // rows)
    total_cells = cols * rows
    covered = 0
    for cy in range(rows):
        for cx in range(cols):
            cx0 = all_x0 + cx * cell_w
            cx1 = min(all_x0 + (cx + 1) * cell_w, all_x1)
            cy0 = all_y0 + cy * cell_h
            cy1 = min(all_y0 + (cy + 1) * cell_h, all_y1)
            cell_pixels = 0
            cell_diff = 0
            for y in range(cy0, cy1):
                base = y * width
                line_bg = row_bg[y] if row_bg else bg
                for x in range(cx0, cx1):
                    if _in_zones(y, x, zones):
                        cell_pixels += 1
                        if abs(gray[base + x] - line_bg) > _CHANGED_DIFF:
                            cell_diff += 1
            if cell_pixels > 0 and (cell_diff / cell_pixels) >= _CELL_COVERED_FRAC:
                covered += 1

    coverage = covered / total_cells if total_cells else 0.0
    return FrameStats(blank=blank, coverage=coverage)


def mean_abs_diff(a: bytes, b: bytes) -> float:
    n = min(len(a), len(b))
    if n == 0:
        return 0.0
    return sum(abs(x - y) for x, y in zip(a, b)) / n


def frame_changed(a: bytes, b: bytes, width: int, height: int, fmt: str = "tiktok") -> bool:
    """True khi ty le pixel co |a-b| > 24 tro len >= 0.0005 (0.05%).

    Dong chu phu duoc loai khoi kiem tra (thay doi chu khong coi la van dong chinh).
    """
    zones = _safe_zone(width, height, fmt)
    changed = 0
    checked = 0
    threshold = _CHANGED_FRACTION
    stride = width
    for y in range(height):
        if not any(y0 <= y < y1 for y0, y1, _, _ in zones):
            continue  # bo dong ngoai vung an toan (bao gom dong chu)
        base = y * stride
        for x in range(width):
            if not _in_zones(y, x, zones):
                continue
            checked += 1
            if abs(a[base + x] - b[base + x]) > _CHANGED_DIFF:
                changed += 1
    if checked == 0:
        return False
    return (changed / checked) >= threshold


_job: tuple = ()  # (frames, width, height, fmt), shared with forked workers without copying the frames


def _inspect_frame(index: int) -> tuple[FrameStats, bool]:
    """So do cua mot khung, va khung co khac khung truoc khong."""
    frames, width, height, fmt = _job
    gray = frames[index][1]
    stats = measure(gray, width, height, histogram_mode(gray, width, height), fmt=fmt,
                    row_bg=row_backgrounds(gray, width, height))
    changed = index == 0 or frame_changed(frames[index - 1][1], gray, width, height, fmt=fmt)
    return stats, changed


def _inspect_all(frames, width: int, height: int, fmt: str, workers: int) -> list[tuple[FrameStats, bool]]:
    global _job
    _job = (frames, width, height, fmt)
    if workers <= 1:
        return [_inspect_frame(i) for i in range(len(frames))]
    with multiprocessing.get_context("fork").Pool(workers) as pool:
        return pool.map(_inspect_frame, range(len(frames)), chunksize=4)


def analyze_frames(
    frames: list[tuple[int, bytes]], width: int, height: int, max_still_s: int, every: int = 1, fmt: str = "tiktok",
    workers: int = 1,
) -> list[str]:
    """Chay quy trac loi tren danh sach (second, bytes); tra ve danh sach thong bao loi."""
    messages: list[str] = []

    inspected = _inspect_all(frames, width, height, fmt, workers)
    threshold = _COVERAGE_THRESHOLD.get(fmt, 0.60)
    still_start = None  # giay cua mau giong dau tien trong doan im hien tai
    low_cov_start = None  # giay bat dau doan coverage thap

    def close_still(end_second: int) -> None:
        nonlocal still_start
        if still_start is not None and (end_second - still_start) > max_still_s:
            messages.append(f"[{still_start}s–{end_second}s] chay im qua {max_still_s}s")
        still_start = None

    def close_low_cov(end_second: int) -> None:
        nonlocal low_cov_start
        if low_cov_start is not None and (end_second - low_cov_start) > max_still_s:
            messages.append(
                f"[{low_cov_start}s–{end_second}s] coverage duoi {threshold:.2f} qua {max_still_s}s"
            )
        low_cov_start = None

    for index, ((second, _), (stats, changed)) in enumerate(zip(frames, inspected)):

        # Bat khung trang (bat ky khung nao cung bao loi).
        if stats.blank:
            messages.append(f"[{second}s] khung trang")

        # Coverage thap: chay den khi gap khung co coverage cao.
        if stats.coverage < threshold:
            if low_cov_start is None:
                low_cov_start = second
        else:
            close_low_cov(second)

        # Chay im: cac mau kep nhau khong thay doi (tru dong chu).
        if not changed:
            if still_start is None:
                still_start = frames[index - 1][0]
        else:
            close_still(second)

    end = frames[-1][0] + every if frames else 0
    close_still(end)
    close_low_cov(end)

    return messages


def _ffprobe_size(path: Path) -> tuple[int, int]:
    out = subprocess.run(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height", "-of", "csv=p=0", str(path),
        ],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    w, h = out.split(",")
    return int(w), int(h)


def _extract_gray_frames(path: Path, width: int, height: int, every: int = 1):
    size = width * height
    proc = subprocess.Popen(
        [
            "ffmpeg", "-v", "error", "-i", str(path),
            "-vf", f"fps=1/{every},format=gray",
            "-f", "rawvideo", "-pix_fmt", "gray", "-",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    frames = []
    second = 0
    while True:
        chunk = proc.stdout.read(size)
        if not chunk or len(chunk) < size:
            break
        frames.append((second, chunk))
        second += every
    proc.stdout.close()
    proc.wait()
    return frames


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.frame_check", description="Kiểm tra khung video")
    parser.add_argument("video", help="đường dẫn file video")
    parser.add_argument("--format", default="tiktok", choices=["tiktok", "youtube"], help="định dạng xuất bản")
    parser.add_argument("--every", type=int, default=1, help="mỗi bao nhiêu giây lấy một khung")
    args = parser.parse_args(argv)

    video = Path(args.video)
    if not video.exists():
        print(f"không tìm thấy video: {video}", file=sys.stderr)
        return 2

    fmt_conf = {"tiktok": {"w": 1080, "h": 1920, "max_still_s": 3},
                "youtube": {"w": 1920, "h": 1080, "max_still_s": 4}}[args.format]
    width, height = fmt_conf["w"], fmt_conf["h"]
    max_still_s = fmt_conf["max_still_s"]

    try:
        width, height = _ffprobe_size(video)
    except Exception:
        pass

    frames = _extract_gray_frames(video, width, height, args.every)
    if not frames:
        print("không trích xuất được khung nào", file=sys.stderr)
        return 2

    messages = analyze_frames(frames, width, height, max_still_s, args.every, fmt=args.format,
                              workers=max(1, (os.cpu_count() or 2) // 3))
    for msg in messages:
        print(msg)

    if messages:
        return 1
    print(f"OK: {len(frames)} khung, không lỗi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
