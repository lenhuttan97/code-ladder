"""Scaffold mot production video: STORYBOARD-<fmt>.md + du an HyperFrames.

Tao `video-engine/productions/<track>/<slug>/` voi:
- STORYBOARD-<fmt>.md (tu template, duong dan lesson duoc dien neu ton tai),
- <fmt>/ = du an HyperFrames chay duoc: chép du an mau tu
  `scenes/hyperframes/gallery/` (hyperframes.json, package.json, meta.json,
  transitions.js, kit.css), them `index.html` goc co kich thuoc theo fmt
  (tiktok 1080x1920, youtube 1920x1080) va chua mount cua nao, chép _kit va
  moi cua scenes/hyperframes/<id>/ (trong scenes/hyperframes, ngoai _kit va
  gallery), font chep sang assets/fonts/.

Tu chay ghi de thu muc da ton tai va chuan dich fmt khong ho tro.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

VIDEO_ROOT = Path(__file__).resolve().parents[2]  # video-engine/
TEMPLATE = VIDEO_ROOT / "templates" / "storyboard.md"
SCENES_HYPERFRAMES = VIDEO_ROOT / "scenes" / "hyperframes"
KIT = SCENES_HYPERFRAMES / "_kit"
GALLERY = SCENES_HYPERFRAMES / "gallery"
FONTS_SRC = VIDEO_ROOT / "brand" / "fonts"

# Dinh dang ho tro: fmt -> (rong, cao)
_FMT_SIZE = {
    "tiktok": (1080, 1920),
    "youtube": (1920, 1080),
}

# Tap du an duoc chep tu gallery (khong sua gallery/ hoi scenes/).
_GALLERY_FILES = (
    "hyperframes.json",
    "package.json",
    "meta.json",
    "transitions.js",
    "kit.css",
)


class ScaffoldError(Exception):
    """Loi khi scaffold (thu muc da ton tai, fmt khong ho tro, khong tim thay lesson)."""


def _find_lesson(track: str, slug: str, repo_root: Path) -> Path | None:
    """Tra ve duong dan lesson.md cua tracks/<track>/L<...>/<slug>/lesson.md neu ton tai."""
    track_dir = repo_root / "tracks" / track
    if not track_dir.is_dir():
        return None
    for level_dir in track_dir.iterdir():
        if not level_dir.is_dir():
            continue
        candidate = level_dir / slug
        if candidate.is_dir() and (candidate / "lesson.md").exists():
            return candidate / "lesson.md"
    return None


def _root_html(width: int, height: int) -> str:
    """Tra ve noi dung index.html goc: kich thuoc theo fmt, chua mount cua nao."""
    return (
        "<!doctype html>\n"
        f'<html lang="vi" data-resolution="{"portrait" if height > width else "landscape"}">\n'
        "  <head>\n"
        '    <meta charset="UTF-8" />\n'
        f'    <meta name="viewport" content="width={width}, height={height}" />\n'
        '    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>\n'
        '    <script src="transitions.js"></script>\n'
        '    <link rel="stylesheet" href="kit.css" />\n'
        "    <style>\n"
        "      * {\n"
        "        margin: 0;\n"
        "        padding: 0;\n"
        "        box-sizing: border-box;\n"
        "      }\n"
        f"      html, body {{\n"
        f"        width: {width}px;\n"
        f"        height: {height}px;\n"
        "        overflow: hidden;\n"
        "        background: var(--night, #0f1b2d);\n"
        "      }\n"
        "      #root {\n"
        "        position: relative;\n"
        "        width: 100%;\n"
        "        height: 100%;\n"
        "        overflow: hidden;\n"
        "        background: var(--night, #0f1b2d);\n"
        "      }\n"
        "    </style>\n"
        "  </head>\n"
        "  <body>\n"
        '    <div\n'
        '      id="root"\n'
        '      data-composition-id="main"\n'
        '      data-start="0"\n'
        f'      data-duration="8"\n'
        f'      data-width="{width}"\n'
        f'      data-height="{height}"\n'
        "    ></div>\n"
        "    <script>\n"
        '      window.__timelines = window.__timelines || {};\n'
        '      window.__timelines["main"] = gsap.timeline({ paused: true });\n'
        "    </script>\n"
        "  </body>\n"
        "</html>\n"
    )


def scaffold(track: str, slug: str, fmt: str, repo_root: Path) -> Path:
    """Tao va tra ve duong dan video-engine/productions/<track>/<slug>/.

    - STORYBOARD-<fmt>.md tu template, thay duong dan lesson; file da viet thi giu nguyen.
    - <fmt>/ = du an HyperFrames chay duoc (du an mau tu gallery + index.html goc).
    - Ngu duong dan da ton tai hoac fmt khong ho tro -> ScaffoldError.
    """
    if fmt not in _FMT_SIZE:
        raise ScaffoldError(f"khong ho tro dinh dang: {fmt}")

    target = repo_root / "video-engine" / "productions" / track / slug
    fmt_dir = target / fmt
    if fmt_dir.exists():
        raise ScaffoldError(f"da ton tai: {fmt_dir}")

    lesson = _find_lesson(track, slug, repo_root)
    if lesson is None:
        raise ScaffoldError(f"khong tim thay lesson.md cho track={track}, slug={slug}")

    target.mkdir(parents=True, exist_ok=True)

    storyboard = target / f"STORYBOARD-{fmt}.md"
    if not storyboard.exists():
        lesson_rel = lesson.relative_to(repo_root).as_posix()
        placeholder = "tracks/<track>/L<n>-<level>/<nnn>-<slug>/lesson.md"
        text = TEMPLATE.read_text(encoding="utf-8").replace(placeholder, lesson_rel)
        storyboard.write_text(text.replace("format: tiktok", f"format: {fmt}", 1), encoding="utf-8")

    # Du an HyperFrames <fmt>/: chép du an tu gallery, them index.html goc.
    fmt_dir.mkdir()
    for name in _GALLERY_FILES:
        src = GALLERY / name
        if src.is_file():
            shutil.copy2(src, fmt_dir / name)
    width, height = _FMT_SIZE[fmt]
    (fmt_dir / "index.html").write_text(_root_html(width, height), encoding="utf-8")

    # chép _kit, moi cua scene (ngoai _kit va gallery), font vao assets/fonts/.
    shutil.copytree(KIT, fmt_dir / "_kit")
    for scene_dir in sorted(SCENES_HYPERFRAMES.iterdir()):
        name = scene_dir.name
        if not scene_dir.is_dir() or name in ("_kit", "gallery"):
            continue
        shutil.copytree(scene_dir, fmt_dir / name)
    fonts_dst = fmt_dir / "assets" / "fonts"
    fonts_dst.mkdir(parents=True)
    for f in sorted(FONTS_SRC.iterdir()):
        if f.is_file():
            shutil.copy2(f, fonts_dst / f.name)

    return target


def main(argv: list[str] | None = None) -> int:
    """CLI: python -m video_tools.scaffold <track> <slug> <fmt> [repo_root]"""
    parser = argparse.ArgumentParser(prog="video_tools.scaffold", description="Scaffold du an video moi")
    parser.add_argument("track", help="track (java, python, ...)")
    parser.add_argument("slug", help="slug bai hoc (<nnn>-<slug>)")
    parser.add_argument("fmt", help="dinh dang (tiktok, youtube)")
    parser.add_argument("repo_root", nargs="?", default=".", help="goc kho (mac duoc thu muc hien tai)")
    args = parser.parse_args(argv)

    try:
        target = scaffold(args.track, args.slug, args.fmt, Path(args.repo_root))
    except ScaffoldError as exc:
        print(f"loi: {exc}", file=sys.stderr)
        return 2
    print(f"da scaffold: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
