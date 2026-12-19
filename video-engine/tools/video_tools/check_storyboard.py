"""Kiểm tra storyboard so với danh mục cảnh và mục lục kho tài sản.

Trả về danh sách Issue.  Thoát mã 1 qua CLI nếu có lỗi (error).  Cảnh báo
(warning) không làm thoát lỗi, trừ khi --final (NEW: chưa dựng thành lỗi).
"""

from __future__ import annotations

import argparse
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


_CUE = re.compile(r"^(\S+)\s*(?:@\s*(.+))?$")
_NUMERIC_OFFSET = re.compile(r"^(\d+(?:\.\d+)?)(ms|s)$")


def _parse_cue(cue: str) -> tuple[str, float | None]:
    r"""Trả về (asset_id, offset_seconds_or_None).

    Offset chỉ được coi là số khi khớp ^\d+(\.\d+)?(ms|s)$. Nếu không khớp
    (ví dụ từ neo như "class"), offset là None: giữ cue, không crash, và
    loại khỏi kiểm tra mật độ SFX (chỉ cue có offset số mới tính dày đặc).
    """
    cue = cue.strip()
    m = _CUE.match(cue)
    if not m:
        return cue, None
    asset_id = m.group(1)
    rest = (m.group(2) or "").strip().strip('"')
    nm = _NUMERIC_OFFSET.match(rest)
    if nm:
        value = float(nm.group(1))
        offset = value / 1000.0 if nm.group(2) == "ms" else value
        return asset_id, offset
    return asset_id, None


def _measure_wav_duration(path: Path) -> float | None:
    """Đo độ dài file WAV (giây) qua ffprobe, hoặc None nếu đo không được."""
    try:
        out = subprocess.run(
            [
                "ffprobe", "-hide_banner", "-v", "error", "-show_entries",
                "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path),
            ],
            capture_output=True, text=True,
        ).stdout.strip()
        return float(out) if out else None
    except Exception:
        return None


def _count_lines(path: Path) -> int | None:
    """Đếm số dòng của file văn bản, hoặc None nếu đọc không được."""
    try:
        return len(path.read_text(encoding="utf-8").splitlines())
    except Exception:
        return None


def _asset_ids_from_slot(slot_def: dict, value) -> list[str]:
    """Lấy danh sách id tài sản từ giá trị ô theo kiểu."""
    stype = slot_def.get("type", "")
    if stype == "asset":
        return [str(value)] if value else []
    if stype == "asset[]":
        try:
            items = json.loads(value) if isinstance(value, str) else value
        except (json.JSONDecodeError, TypeError):
            return []
        return [str(x) for x in (items or [])]
    return []


def _check_asset(asset_id: str, index_by_id: dict, library_root: Path, scene: int | None, issues: list[Issue]) -> None:
    asset = index_by_id.get(asset_id)
    if asset is None:
        issues.append(Issue("error", scene, "unknown_asset_id", f"id '{asset_id}' không có trong index.json"))
        return
    if asset.get("status") == "deprecated":
        issues.append(Issue("error", scene, "asset_deprecated", f"tài sản '{asset_id}' đã bị đánh dấu deprecated"))
    if not asset.get("monetized_ok", True):
        issues.append(Issue("error", scene, "asset_not_monetizable", f"tài sản '{asset_id}' không được phép monetized"))
    file_rel = asset.get("file", "")
    if file_rel and not (library_root / file_rel).exists():
        issues.append(Issue("error", scene, "asset_file_missing", f"file '{file_rel}' của '{asset_id}' không có trên disk"))


def _scene_format_range(catalog: dict, fmt: str) -> tuple[float, float]:
    conf = catalog.get("formats", {}).get(fmt, {})
    lo, hi = conf.get("scene_s", [0, float("inf")])
    return float(lo), float(hi)


def check_storyboard(
    sb,
    catalog: dict,
    index: dict,
    repo_root: Path,
    library_root: Path,
    final: bool = False,
    voice_wav: Path | None = None,
) -> list[Issue]:
    issues: list[Issue] = []
    scenes = sb.scenes
    if not scenes:
        issues.append(Issue("error", None, "empty_storyboard", "storyboard không có cảnh nào"))
        return issues

    fmt = str(sb.globals.get("format", "tiktok"))
    level = sb.globals.get("level")
    dur_lo, dur_hi = _scene_format_range(catalog, fmt)
    index_by_id = {a.get("id"): a for a in index.get("assets", [])}

    # Thời gian bắt đầu tích lũy của mỗi cảnh (giây), dùng cho SFX density.
    scene_start: list[float] = []
    cursor = 0.0
    for sc in scenes:
        scene_start.append(cursor)
        cursor += sc.duration_s

    # Số cảnh code/terminal trong tiktok (teaser: tối đa 2 cảnh code/terminal).
    code_terminal_count = 0

    # Tất cả cue có offset số (giây tuyệt đối), dùng kiểm tra SFX dày đặc.
    numeric_cues: list[tuple[float, int, str]] = []

    for i, sc in enumerate(scenes):
        cat_scene = catalog.get("scenes", {}).get(sc.type)
        if cat_scene is None:
            issues.append(Issue("error", sc.number, "unknown_scene_type", f"loại cảnh '{sc.type}' không có trong catalog"))
            continue

        # Ràng buộc cấp độ (L0 không dùng code/terminal/mistake…).
        levels = cat_scene.get("levels", [])
        if levels and level not in levels:
            issues.append(
                Issue("error", sc.number, "scene_not_allowed_for_level", f"cảnh '{sc.type}' không cho phép cấp độ {level}")
            )

        # Thời lượng cảnh nằm trong khoảng định nghĩa của định dạng.
        # Cảnh ngắn theo thiết kế (hook, react, intro kênh 1,5 s / 3,6 s) được miễn.
        if sc.type not in ("hook", "react", "intro") and not (dur_lo <= sc.duration_s <= dur_hi):
            issues.append(
                Issue(
                    "error",
                    sc.number,
                    "scene_duration_out_of_range",
                    f"thời lượng {sc.duration_s}s ngoài khoảng {dur_lo}–{dur_hi}s cho {fmt}",
                )
            )

        # Ô slots bị JSON không hợp lệ.
        if sc.slots_invalid:
            issues.append(Issue("error", sc.number, "invalid_slots_json", "ô slots không phải JSON hợp lệ"))

        # Ô bắt buộc.
        required = [s for s in cat_scene.get("slots", []) if s.get("required")]
        missing = [s["name"] for s in required if s["name"] not in sc.slots]
        if missing:
            issues.append(
                Issue(
                    "error",
                    sc.number,
                    "missing_required_slot",
                    f"thiếu ô bắt buộc: {', '.join(missing)}",
                )
            )

        # Mỗi ô có giá trị.
        for name, value in sc.slots.items():
            slot_def = next((s for s in cat_scene.get("slots", []) if s["name"] == name), None)
            if slot_def is None:
                continue  # ô không khai báo trong catalog: bỏ qua
            stype = slot_def.get("type", "")

            # Ô giá trị NEW: tài sản chưa dựng -> báo một lần, bỏ qua kiểm tra khác.
            if isinstance(value, str) and value.startswith("NEW:"):
                _new_asset(sc.number, final, issues)
                continue

            if stype in ("asset", "asset[]"):
                for asset_id in _asset_ids_from_slot(slot_def, value):
                    if isinstance(asset_id, str) and asset_id.startswith("NEW:"):
                        _new_asset(sc.number, final, issues)
                        continue
                    _check_asset(asset_id, index_by_id, library_root, sc.number, issues)
            elif stype == "path":
                if not (repo_root / value).exists():
                    issues.append(Issue("error", sc.number, "path_slot_missing_file", f"file '{value}' không có trên disk"))

        # Cue âm thanh.
        for cue in sc.sound:
            asset_id, offset = _parse_cue(cue)
            if offset is not None:
                numeric_cues.append((scene_start[i] + offset, i, cue))
            if asset_id and not asset_id.startswith("NEW:"):
                _check_asset(asset_id, index_by_id, library_root, sc.number, issues)

        # Cảnh react quá dài (trên 3 giây).
        if sc.type == "react" and sc.duration_s > 3.0:
            issues.append(
                Issue(
                    "warning",
                    sc.number,
                    "react_too_long",
                    f"cảnh react '{sc.type}' quá dài {sc.duration_s}s (> 3 giây)",
                )
            )

        # Cảnh code không có code.output và không theo sau bởi cảnh terminal.
        if sc.type == "code" and "code.output" not in sc.slots:
            next_scene = scenes[i + 1] if i + 1 < len(scenes) else None
            if next_scene is None or next_scene.type != "terminal":
                issues.append(
                    Issue(
                        "warning",
                        sc.number,
                        "code_without_output",
                        f"cảnh code '{sc.number}' không có code.output và không theo sau bởi cảnh terminal",
                    )
                )

        # Quy tắc tiktok (teaser).
        if fmt == "tiktok":
            # Đếm cảnh code/terminal (tối đa 2 cảnh).
            if sc.type in ("code", "terminal"):
                code_terminal_count += 1
            # Không dùng cảnh terminal trong tiktok.
            if sc.type == "terminal":
                issues.append(
                    Issue(
                        "warning",
                        sc.number,
                        "tiktok_terminal",
                        "cảnh terminal không dùng trong tiktok (chỉ youtube)",
                    )
                )
            # code slot có file quá 8 dòng.
            if sc.type == "code":
                code_file = sc.slots.get("code.file")
                if code_file:
                    n_lines = _count_lines(repo_root / code_file)
                    if n_lines is not None and n_lines > 8:
                        issues.append(
                            Issue(
                                "warning",
                                sc.number,
                                "tiktok_code_too_long",
                                f"file mã '{code_file}' có {n_lines} dòng > 8 dòng (tiktok)",
                            )
                        )

    # SFX dày đặc: hai cue có offset số cách nhau dưới 4 giây.
    numeric_cues.sort(key=lambda c: c[0])
    for j in range(1, len(numeric_cues)):
        if numeric_cues[j][0] - numeric_cues[j - 1][0] < 4.0:
            issues.append(
                Issue("error", numeric_cues[j][1], "sfx_too_dense", f"hai SFX cách nhau dưới 4 giây (cue '{numeric_cues[j][2]}')")
            )
            break  # báo lỗi này một lần

    # Cảnh đầu tiên phải là hook.
    first_scene = scenes[0]
    if first_scene.type != "hook":
        issues.append(
            Issue(
                "warning",
                first_scene.number,
                "first_scene_not_hook",
                f"cảnh đầu tiên phải là hook, không phải '{first_scene.type}'",
            )
        )
    else:
        # Hook không được quá dài: 8s tiktok / 12s youtube.
        hook_max = 8.0 if fmt == "tiktok" else 12.0
        if first_scene.duration_s > hook_max:
            issues.append(
                Issue(
                    "warning",
                    first_scene.number,
                    "hook_too_long",
                    f"cảnh đầu tiên (hook) quá dài {first_scene.duration_s}s > {hook_max}s ({fmt})",
                )
            )

    # Khoảng cách giữa các cảnh react (hoặc từ đầu) không được quá 120s (chỉ youtube).
    if fmt == "youtube":
        react_starts = [(scene_start[i], i, sc) for i, sc in enumerate(scenes) if sc.type == "react"]
        prev_start = None
        for start, idx, sc in react_starts:
            gap = start if prev_start is None else start - prev_start
            if gap > 120.0:
                issues.append(
                    Issue(
                        "warning",
                        sc.number,
                        "react_gap_too_long",
                        f"khoảng cách giữa các cảnh react quá 120s (cảnh react số {sc.number})",
                    )
                )
            prev_start = start

    total_duration = cursor

    # TikTok teaser: tối đa 2 cảnh code/terminal.
    if fmt == "tiktok" and code_terminal_count > 2:
        issues.append(
            Issue(
                "warning",
                None,
                "tiktok_too_much_code",
                f"tiktok có {code_terminal_count} cảnh code/terminal > 2",
            )
        )

    # TikTok teaser: tổng thời lượng không được dưới 45s.
    if fmt == "tiktok" and total_duration < 45.0:
        issues.append(
            Issue(
                "warning",
                None,
                "tiktok_too_short",
                f"tiktok tổng {total_duration:.0f}s < 45s",
            )
        )

    # Thời lượng tổng storyboard so với file giọng đọc (ffprobe).
    total_duration = cursor
    if voice_wav is not None and voice_wav.exists():
        voice_duration = _measure_wav_duration(voice_wav)
        if voice_duration is not None and voice_duration > 0:
            chenh_lech = abs(total_duration - voice_duration) / voice_duration
            if chenh_lech > 0.10:
                issues.append(
                    Issue(
                        "warning",
                        None,
                        "voice_length_mismatch",
                        f"thời lượng storyboard {total_duration:.2f}s khác độ dài giọng đọc {voice_duration:.2f}s ({chenh_lech*100:.0f}%) quá 10%",
                    )
                )

    return issues


def _new_asset(scene: int, final: bool, issues: list[Issue]) -> None:
    if final:
        issues.append(Issue("error", scene, "new_asset_pending", "còn NEW: chưa dựng vào kho"))
    else:
        issues.append(Issue("warning", scene, "new_asset_pending", "còn NEW: chưa dựng vào kho"))


def _find_repo_root(storyboard_path: Path) -> Path:
    cur = storyboard_path.resolve()
    for dir_ in [cur, *cur.parents]:
        if (dir_ / "video-engine" / "schema" / "scene-catalog.json").exists():
            return dir_
    return Path.cwd()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.check_storyboard", description="Kiểm tra STORYBOARD.md")
    parser.add_argument("storyboard", help="đường dẫn file STORYBOARD.md")
    parser.add_argument("--final", action="store_true", help="NEW: bị coi là lỗi thay vì cảnh báo")
    parser.add_argument("--voice", help="đường dẫn file WAV giọng đọc để so sánh thời lượng")
    args = parser.parse_args(argv)

    sb_path = Path(args.storyboard)
    repo_root = _find_repo_root(sb_path)
    catalog_path = repo_root / "video-engine" / "schema" / "scene-catalog.json"
    if not catalog_path.exists():
        print(f"không tìm thấy catalog: {catalog_path}", file=sys.stderr)
        return 2
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    index_path = repo_root / "video-engine" / "library" / "index.json"
    library_root = repo_root / "video-engine" / "library"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {"assets": []}

    from .storyboard import parse_storyboard

    sb = parse_storyboard(sb_path)
    issues = check_storyboard(
        sb, catalog, index, repo_root, library_root,
        final=args.final, voice_wav=Path(args.voice) if args.voice else None,
    )

    for issue in issues:
        tag = "LỖI" if issue.level == "error" else "cảnh báo"
        scene_txt = f"cảnh {issue.scene}" if issue.scene is not None else "tổng thể"
        print(f"[{tag}] {issue.code}: {issue.message} ({scene_txt})")

    if any(i.level == "error" for i in issues):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
