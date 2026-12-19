"""Cat khoang lang: moi canh dai bang loi doc cua no + duoi (tail).

Doc moc tung tu (host captions trong index.html, hoac --words), dat cac canh noi
tiep nhau, cat lai file giong theo canh, doi moc tu va SFX theo canh cua chung.
Vi tri loi doc so voi dau canh giu nguyen nen animation van khop loi.
Chay truoc `video_tools.xfade`.
"""

import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

from video_tools.xfade import _HOST, _parse, _set_attr

INTRO_EXIT_S = 0.3  # the scene after the intro starts under the intro's own fade-out
VOICE_TAIL_S = 0.3  # old voice kept after a scene's last word (breath, reverb)
_CAPTIONS = re.compile(r"(data-composition-id=\"captions\"[^>]*?data-variable-values=')([^']*)(')")
_AUDIO = re.compile(r'<audio id="([\w-]+)"[^>]*?></audio>')


class RetimeError(RuntimeError):
    pass


def retime(project: Path, tail: float = 0.8, last_tail: float = 1.0, words_file: Path | None = None) -> float:
    """Rewrite the project's timeline; returns the new total duration in seconds."""
    index = project / "index.html"
    s = index.read_text(encoding="utf-8")
    hosts = [_parse(m) for m in _HOST.finditer(s)]
    scenes = sorted((h for h in hosts if 'data-track-kind="captions"' not in h["tag"]), key=lambda h: h["start"])
    words = _read_words(s, words_file)
    voice = re.search(r'<audio id="voice"[^>]*? src="([^"]+)"', s)
    if not voice:
        raise RetimeError("index.html khong co <audio id=\"voice\">")

    old_start = {h["id"]: h["start"] for h in scenes}
    old_next = {a["id"]: b["start"] for a, b in zip(scenes, scenes[1:])}
    old_next[scenes[-1]["id"]] = scenes[-1]["start"] + scenes[-1]["dur"]
    by_scene = {h["id"]: [w for w in words if h["start"] <= w["start"] < old_next[h["id"]]] for h in scenes}

    new = {}
    t = 0.0
    for i, h in enumerate(scenes):
        if i and scenes[i - 1]["comp"] == "intro":
            t -= INTRO_EXIT_S
        ws = by_scene[h["id"]]
        end_pad = last_tail if i == len(scenes) - 1 else tail
        dur = round(ws[-1]["end"] - h["start"] + end_pad, 3) if ws else h["dur"]
        new[h["id"]] = (round(t, 3), dur)
        t += dur
    total = round(t, 3)
    delta = {k: new[k][0] - old_start[k] for k in new}

    def scene_at(sec):
        return next(h["id"] for h in reversed(scenes) if h["start"] <= sec + 1e-6)

    shifted = [{**w, "start": round(w["start"] + delta[scene_at(w["start"])], 3),
                "end": round(w["end"] + delta[scene_at(w["start"])], 3)} for w in words]
    (project / "assets/words-retimed.json").write_text(json.dumps(shifted, ensure_ascii=False), encoding="utf-8")
    _cut_voice(project / voice.group(1), project / "assets/voice-retimed.wav", scenes, by_scene, new, total)

    for h in sorted(hosts, key=lambda h: h["pos"], reverse=True):
        start, dur = new.get(h["id"], (0, total))
        tag = _set_attr(_set_attr(h["tag"], "data-start", f"{start:g}"), "data-duration", f"{dur:g}")
        s = s[:h["pos"]] + tag + s[h["pos"] + len(h["tag"]):]
        if h["id"] in new:
            _set_clip(project / h["src"], h["comp"], dur)
    s = re.sub(r'(<div id="root" data-composition-id="main" data-start="0" data-duration=")[0-9.]+"',
               rf'\g<1>{total:g}"', s)
    s = _CAPTIONS.sub(lambda m: m.group(1) + _caption_values(m.group(2), shifted) + m.group(3), s)
    s = _AUDIO.sub(lambda m: _move_audio(m.group(0), m.group(1), delta, scene_at, total), s)
    index.write_text(s, encoding="utf-8")
    return total


def _read_words(s: str, words_file: Path | None) -> list[dict]:
    if words_file:
        return json.loads(words_file.read_text(encoding="utf-8"))
    m = _CAPTIONS.search(s)
    if not m:
        raise RetimeError("khong co host captions; truyen --words <words.json>")
    return json.loads(json.loads(html.unescape(m.group(2)))["captions"])


def _caption_values(raw: str, words: list[dict]) -> str:
    values = json.loads(html.unescape(raw))
    values["captions"] = json.dumps(words, ensure_ascii=False)
    return json.dumps(values, ensure_ascii=False).replace("'", "&#39;")


def _move_audio(tag: str, aid: str, delta: dict, scene_at, total: float) -> str:
    if aid == "voice":
        tag = re.sub(r' src="[^"]*"', ' src="assets/voice-retimed.wav"', tag, count=1)
        return _set_attr(_set_attr(tag, "data-start", "0"), "data-duration", f"{total:g}")
    start = float(re.search(r' data-start="([0-9.]+)"', tag).group(1))
    return _set_attr(tag, "data-start", f"{round(start + delta[scene_at(start)], 3):g}")


def _set_clip(path: Path, comp: str, dur: float) -> None:
    t = path.read_text(encoding="utf-8")
    t, n = re.subn(rf'(id="{comp}-clip" class="clip" data-start="0" data-duration=")[0-9.]+"', rf'\g<1>{dur:g}"', t)
    if n != 1:
        raise RetimeError(f"{path}: khong thay #{comp}-clip")
    path.write_text(t, encoding="utf-8")


def _cut_voice(src: Path, dst: Path, scenes: list[dict], by_scene: dict, new: dict, total: float) -> None:
    """Each scene's voice window keeps its offset from the scene start, placed at the new start."""
    parts, labels = [], []
    for h in scenes:
        ws = by_scene[h["id"]]
        if not ws:
            continue
        end = round(ws[-1]["end"] + VOICE_TAIL_S, 3)
        label = f"[v{len(labels)}]"
        parts.append(f"[0:a]atrim={h['start']}:{end},asetpts=PTS-STARTPTS,"
                     f"adelay={round(new[h['id']][0] * 1000)}:all=1{label}")
        labels.append(label)
    if not labels:
        raise RetimeError("khong co tu nao trong cac canh")
    graph = ";".join(parts) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0,apad=whole_dur={total}[out]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-filter_complex", graph, "-map", "[out]",
                    "-t", str(total), "-ar", "48000", str(dst)], check=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.retime", description="Cat khoang lang giua cac canh")
    parser.add_argument("project", help="thu muc du an HyperFrames (co index.html)")
    parser.add_argument("--tail", type=float, default=0.8, help="giay giu lai sau tu cuoi moi canh")
    parser.add_argument("--last-tail", type=float, default=1.0, help="giay giu lai o canh cuoi")
    parser.add_argument("--words", type=Path, help="words JSON khi index khong co host captions")
    args = parser.parse_args(argv)
    try:
        total = retime(Path(args.project), args.tail, args.last_tail, args.words)
    except (OSError, ValueError, RetimeError, subprocess.CalledProcessError) as exc:
        print(f"loi: {exc}", file=sys.stderr)
        return 2
    print(f"tong {total:g} s -> assets/voice-retimed.wav, assets/words-retimed.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
