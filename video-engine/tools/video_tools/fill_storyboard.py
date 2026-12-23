"""Dien phan lap lai cua STORYBOARD-<fmt>.md va kiem tu neo truoc khi thu giong.

Nguoi viet chi can `type`, `voiceover`, `slots` (va `hold`, `sound` khi can) cho moi canh.
Lenh nay danh so lai canh, them `duration` uoc luong, `transition_in`, `layout`, `camera`,
sinh lai `beats`, roi bao moi tu neo khong co trong loi doc. Chay lai bao nhieu lan cung duoc.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from video_tools.build_project import INTRO, TAIL_S, BuildError, find_anchor
from video_tools.storyboard import Scene, _parse_frontmatter, _parse_scene_body

SYLLABLES_PER_S = 4.3  # measured on the voice "Hải Đăng"
LAYOUT = {
    "tiktok": "vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248",
    "youtube": ".is-wide, nội dung trong x 160–1760, y 90–950",
}
ORDER = ("type", "duration", "transition_in", "layout", "camera", "voiceover", "hold", "slots", "beats", "sound")


def estimate(scene: Scene) -> float:
    if scene.type == "intro":
        return INTRO[scene.slots.get("intro.mode", "long")]["dur"]
    return round(len(scene.voiceover.split()) / SYLLABLES_PER_S + TAIL_S + scene.hold_s, 1)


def anchor_problems(scene: Scene) -> list[str]:
    words = [{"text": w} for w in scene.voiceover.split()]
    problems, since = [], 0
    for item in scene.slots.get("board.items", []):
        if "at" in item:
            try:
                since = find_anchor(item["at"], words, since)[1]
            except BuildError as exc:
                problems.append(str(exc))
    loose = [v for k, v in scene.slots.items() if k.endswith("_at")]
    loose += [s.partition("@")[2].strip().strip('"') for s in scene.sound]
    for phrase in loose:
        if re.fullmatch(r"\d+(\.\d+)?(ms|s)", phrase):
            continue
        try:
            find_anchor(phrase, words, 0)
        except BuildError as exc:
            problems.append(str(exc))
    return problems


def _fill_scene(number: int, title: str, body: str, fmt: str, after_hook_cut: str) -> tuple[str, Scene]:
    scene = _parse_scene_body(number, title, body)
    lines = {m[1]: m[2] for m in re.finditer(r"^- (\w+): ?(.*)$", body, re.M)}
    lines.setdefault("duration", f"{estimate(scene):g}s")
    lines.setdefault("transition_in", after_hook_cut)
    lines.setdefault("layout", LAYOUT[fmt])
    lines.setdefault("camera", "drift")
    beats = [f'"{i["at"]}" → {i["t"]}' for i in scene.slots.get("board.items", []) if "at" in i]
    if beats:
        lines["beats"] = "; ".join(beats)
    keys = [k for k in ORDER if k in lines] + [k for k in lines if k not in ORDER]
    return f"## Scene {number} — {title}\n\n" + "".join(f"- {k}: {lines[k]}\n" for k in keys) + "\n", scene


def fill(text: str) -> tuple[str, list[str], float]:
    """(new text, problems, estimated seconds)."""
    fmt = _parse_frontmatter(text)[0]["format"]
    parts = re.split(r"^## (?:Scene|Frame) \d+ — (.+)$", text, flags=re.M)
    out, problems, total = parts[0], [], 0.0
    tail = ""
    for n, (title, body) in enumerate(zip(parts[1::2], parts[2::2]), start=1):
        body, sep, rest = body.partition("\n## ")
        tail = sep.lstrip("\n") + rest
        kind = re.search(r"^- type: (\S+)", body, re.M)
        cut = "cut" if n == 1 else "intro" if kind and kind[1] == "intro" else "xfade"
        block, scene = _fill_scene(n, title.strip(), body, fmt, cut)
        out += block
        total += estimate(scene)
        problems += [f"canh {n}: {p}" for p in anchor_problems(scene)]
        if scene.slots_invalid:
            problems.append(f"canh {n}: slots khong phai JSON hop le")
    return (out + tail).rstrip("\n") + "\n", problems, total


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.fill_storyboard", description=__doc__.splitlines()[0])
    parser.add_argument("storyboard", type=Path)
    path = parser.parse_args(argv).storyboard
    text, problems, seconds = fill(path.read_text(encoding="utf-8"))
    path.write_text(text, encoding="utf-8")
    print("\n".join(problems) or "OK: moi tu neo deu co trong loi doc")
    print(f"uoc tinh {seconds:.0f} s ({seconds / 60:.1f} phut)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
