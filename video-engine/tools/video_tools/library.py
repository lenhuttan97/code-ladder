"""Kiểm tra mục lục kho tài sản (`video-engine/library/index.json`).

Trả về danh sách Issue (cùng cấu trúc với check_storyboard).  CLI:
    uv run python -m video_tools.library check [library_root]
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Issue:
    level: str  # "error" | "warning"
    scene: int | None
    code: str
    message: str


_ID_RE = re.compile(r"^[a-z]+__[a-z]+__[a-z0-9-]+__v[0-9]+$")

_REQUIRED_FIELDS = [
    "id", "type", "subtype", "tags", "file", "license", "license_url",
    "source", "source_url", "attribution_required", "attribution_text",
    "monetized_ok", "offline_ok", "first_used_lesson", "last_verified", "status",
]

_VALID_STATUS = {"active", "deprecated"}


def _credits_ids(library_root: Path) -> set[str]:
    credits = library_root / "credits.md"
    if not credits.exists():
        return set()
    text = credits.read_text(encoding="utf-8")
    return set(re.findall(r"`([^`]+)`", text))


def _measure_peak_dbfs(path: Path) -> float | None:
    """Trả về mức cao nhất (dBFS) của file âm thanh qua ffmpeg volumedetect, hoặc None nếu đo không được."""
    try:
        out = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
            capture_output=True, text=True,
        ).stderr
        m = re.search(r"max_volume:\s*([0-9.-]+)\s*dB", out)
        return float(m.group(1)) if m else None
    except Exception:
        return None


def validate_index(index: dict, library_root: Path) -> list[Issue]:
    issues: list[Issue] = []
    assets = index.get("assets", [])
    if not isinstance(assets, list):
        issues.append(Issue("error", None, "bad_index_format", "'assets' phải là danh sách"))
        return issues

    seen_ids: set[str] = set()
    credit_ids = _credits_ids(library_root)

    for asset in assets:
        aid = asset.get("id")
        scene: int | None = None

        # Định dạng id.
        if not isinstance(aid, str) or not _ID_RE.match(aid):
            issues.append(Issue("error", scene, "bad_id_format",
                                f"id '{aid}' không khớp <type>__<subtype>__<descriptor>__v<n>"))
            continue

        # Trùng id.
        if aid in seen_ids:
            issues.append(Issue("error", scene, "duplicate_id", f"id '{aid}' xuất hiện nhiều lần"))
        seen_ids.add(aid)

        # Trường bắt buộc (chung + bổ sung cho SFX).
        missing = [f for f in _REQUIRED_FIELDS if f not in asset]
        if asset.get("type") == "sfx":
            for f in ("peak_dbfs", "duration_s"):
                if f not in asset:
                    missing.append(f)
        if missing:
            issues.append(Issue("error", scene, "missing_field",
                                f"thiếu trường: {', '.join(missing)}"))

        # Trùng tên file với id.
        file_rel = asset.get("file", "")
        if isinstance(file_rel, str) and file_rel:
            file_stem = Path(file_rel).stem
            if file_stem != aid:
                issues.append(Issue("error", scene, "id_file_mismatch",
                                    f"tên file '{file_stem}' khác id '{aid}'"))

        # File phải tồn tại trong kho.
        if isinstance(file_rel, str) and file_rel and not (library_root / file_rel).exists():
            issues.append(Issue("error", scene, "file_missing",
                                f"file '{file_rel}' không có trong kho"))

        # SFX không được im (peak < -12 dBFS).
        if asset.get("type") == "sfx" and isinstance(file_rel, str) and file_rel:
            peak = _measure_peak_dbfs(library_root / file_rel)
            if peak is None:
                issues.append(Issue("error", scene, "silent_sfx", f"không đo được peak của SFX '{aid}'"))
            elif peak < -12.0:
                issues.append(Issue("error", scene, "silent_sfx",
                                    f"SFX '{aid}' peak {peak} dBFS < -12 dBFS (âm im / quá nhỏ)"))

        # Yêu cầu dẫn nguồn thì id phải có trong credits.md.
        if asset.get("attribution_required") and aid not in credit_ids:
            issues.append(Issue("error", scene, "attribution_without_credit",
                                f"tài sản '{aid}' yêu cầu dẫn nguồn nhưng chưa có trong credits.md"))

        # Trạng thái hợp lệ.
        if asset.get("status") not in _VALID_STATUS:
            issues.append(Issue("error", scene, "bad_status",
                                f"trạng thái '{asset.get('status')}' không hợp lệ"))

    return issues


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(prog="video_tools.library", description="Kiểm tra index.json kho tài sản")
    parser.add_argument("command", nargs="?", default="check", help="lệnh (chỉ hỗ trợ 'check')")
    parser.add_argument("library_root", nargs="?", default=None, help="thư mục gốc kho (mặc định video-engine/library)")
    args = parser.parse_args(argv)

    if args.command != "check":
        print(f"lệnh không hỗ trợ: {args.command}", file=sys.stderr)
        return 2

    if args.library_root:
        library_root = Path(args.library_root)
    else:
        library_root = Path(__file__).resolve().parents[2] / "library"

    index_path = library_root / "index.json"
    if not index_path.exists():
        print(f"không tìm thấy index.json: {index_path}", file=sys.stderr)
        return 2

    index = json.loads(index_path.read_text(encoding="utf-8"))
    issues = validate_index(index, library_root)

    for issue in issues:
        print(f"[{issue.level}] {issue.code}: {issue.message}")

    if any(i.level == "error" for i in issues):
        return 1
    print(f"OK: {assets_count(index)} tài sản, không lỗi")
    return 0


def assets_count(index: dict) -> int:
    return len(index.get("assets", []))


if __name__ == "__main__":
    sys.exit(main())
