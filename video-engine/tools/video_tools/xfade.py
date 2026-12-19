"""Hoa canh (crossfade) moi diem cat cua mot du an HyperFrames.

Canh truoc keo dai them de canh sau chong len; host canh sau co z-index cao hon
va timeline goc `main` tween opacity cua no 0 -> 1; moi diem cat co whoosh.
Loi doc giu nguyen vi tri vi canh sau khong doi data-start.
Intro tu mo nen cua no: chi keo dai canh truoc 0,2 s, khong fade host, khong whoosh.
"""

import argparse
import re
import sys
from pathlib import Path

XFADE_S = 0.4
INTRO_OVERLAP_S = 0.2
WHOOSH = "assets/sfx__transition__whoosh__v1.wav"
CAPTIONS_Z = 50
_MAIN_TL = 'window.__timelines["main"] = gsap.timeline({ paused: true });'
# Attribute values (variable JSON) may contain '>': skip quoted strings.
_HOST = re.compile(r'<div id="([\w-]+)"(?:[^>"\']|"[^"]*"|\'[^\']*\')*\bdata-composition-src="[^"]*"'
                   r'(?:[^>"\']|"[^"]*"|\'[^\']*\')*>')


class XfadeError(RuntimeError):
    pass


def apply_xfade(project: Path) -> int:
    """Apply crossfades to every cut; returns the number of cuts. Refuses a second run."""
    index = project / "index.html"
    s = index.read_text(encoding="utf-8")
    if _MAIN_TL not in s:
        raise XfadeError("index.html khong co timeline main goc (da hoa canh roi?)")
    if not (project / WHOOSH).is_file():
        raise XfadeError(f"thieu {WHOOSH} trong du an")

    hosts = [_parse(m) for m in _HOST.finditer(s)]
    scenes = sorted((h for h in hosts if 'data-track-kind="captions"' not in h["tag"]), key=lambda h: h["start"])
    edits, scene_files, fades, whooshes = {}, {}, [], []

    for z, (out, inc) in enumerate(zip(scenes, scenes[1:]), start=2):
        is_intro = inc["comp"] == "intro"
        if out["start"] + out["dur"] <= inc["start"] + 1e-6:
            new_dur = round(out["dur"] + (INTRO_OVERLAP_S if is_intro else XFADE_S), 3)
            edits.setdefault(out["id"], {})["data-duration"] = f"{new_dur:g}"
            scene_files[out["id"]] = (project / out["src"], out["comp"], out["dur"], new_dur)
        edits.setdefault(inc["id"], {})["style"] = f"z-index:{z}"
        if not is_intro:
            fades.append(f'      tl.fromTo("#{inc["id"]}", {{ opacity: 0 }}, {{ opacity: 1, duration: {XFADE_S}, '
                         f'ease: "power1.inOut", immediateRender: false }}, {inc["start"]:g});')
            whooshes.append(f'      <audio id="cut-{inc["id"]}" class="clip" src="{WHOOSH}" data-start="{inc["start"]:g}" '
                            f'data-duration="0.45" data-track-index="{40 + len(whooshes)}" data-volume="0.5"></audio>\n')
    edits.setdefault(scenes[0]["id"], {})["style"] = "z-index:1"
    for h in hosts:
        if h not in scenes:
            edits.setdefault(h["id"], {})["style"] = f"z-index:{CAPTIONS_Z}"

    for path, comp, old, new in scene_files.values():
        _extend_scene(path, comp, old, new)
    for h in sorted(hosts, key=lambda h: h["pos"], reverse=True):
        tag = h["tag"]
        for attr, value in edits.get(h["id"], {}).items():
            tag = _set_attr(tag, attr, value)
        s = s[:h["pos"]] + tag + s[h["pos"] + len(h["tag"]):]
    first_audio = s.index("<audio")
    line_start = s.rfind("\n", 0, first_audio) + 1
    s = s[:line_start] + "".join(whooshes) + s[line_start:]
    s = s.replace(_MAIN_TL, "// Each scene host fades in over the previous one (hosts overlap).\n"
                  "      var tl = gsap.timeline({ paused: true });\n" + "\n".join(fades)
                  + '\n      window.__timelines["main"] = tl;')
    index.write_text(s, encoding="utf-8")
    return len(fades)


def _parse(m: re.Match) -> dict:
    tag = m.group(0)

    def attr(name):
        found = re.search(rf' {name}="([^"]*)"', tag)
        if not found:
            raise XfadeError(f"host {m.group(1)} thieu {name}")
        return found.group(1)

    return {"id": m.group(1), "tag": tag, "pos": m.start(), "comp": attr("data-composition-id"),
            "src": attr("data-composition-src"), "start": float(attr("data-start")),
            "dur": float(attr("data-duration"))}


def _set_attr(tag: str, attr: str, value: str) -> str:
    if re.search(rf' {attr}="[^"]*"', tag):
        return re.sub(rf' {attr}="[^"]*"', f' {attr}="{value}"', tag, count=1)
    return tag[:-1] + f' {attr}="{value}">'


def _extend_scene(path: Path, comp: str, old: float, new: float) -> None:
    """The scene's own clip must last as long as its host, or its content vanishes early."""
    t = path.read_text(encoding="utf-8")
    t, n = re.subn(rf'(id="{comp}-clip" class="clip" data-start="0" data-duration=")[0-9.]+"', rf'\g<1>{new:g}"', t)
    if n != 1:
        raise XfadeError(f"{path}: khong thay #{comp}-clip")
    # Slow zoom over the whole scene keeps running through the overlap.
    t = t.replace(f"scale: 1.035, duration: {old:g}", f"scale: 1.035, duration: {new:g}")
    path.write_text(t, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.xfade", description="Hoa canh moi diem cat")
    parser.add_argument("project", help="thu muc du an HyperFrames (co index.html)")
    args = parser.parse_args(argv)
    try:
        n = apply_xfade(Path(args.project))
    except (OSError, XfadeError) as exc:
        print(f"loi: {exc}", file=sys.stderr)
        return 2
    print(f"{n} diem cat hoa canh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
