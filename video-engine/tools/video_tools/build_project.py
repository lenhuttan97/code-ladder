"""Dung du an HyperFrames tu STORYBOARD-<fmt>.md (Step 12-15 cua quy trinh video).

Storyboard la nguon duy nhat. Lenh nay:
1. ghi assets/voice-<fmt>.txt, thu tung dong bang voice/tts.py --lines (dong khong doi thi giu ban cu);
2. xep canh: moi canh dai bang loi doc + 0,8 s (+ `hold`), nen khong can chay `retime`;
3. lay moc tung tu bang whisper, giu chu theo kich ban, doi tu neo (`at`) thanh giay;
4. chep moi canh thanh ban rieng (board, board-2, ...) va sinh lai index.html;
5. ghi thoi luong that vao storyboard.
Chay lai bao nhieu lan cung duoc; sau do chay `video_tools.xfade` dung mot lan.
"""

from __future__ import annotations

import argparse
import array
import difflib
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import wave
from pathlib import Path

from video_tools.scaffold import _FMT_SIZE, _root_html
from video_tools.storyboard import Scene, parse_storyboard

VIDEO_ROOT = Path(__file__).resolve().parents[2]
REPO = VIDEO_ROOT.parent
SCENES = VIDEO_ROOT / "scenes" / "hyperframes"
LIBRARY = VIDEO_ROOT / "library"
HF = ["node", str(REPO / ".claude/skills/hyperframes/scripts/plugin-cli.mjs")]
VOICE = "Hải Đăng"
RATE = 48000
FIRST_LEAD_S, LEAD_S, TAIL_S, LAST_TAIL_S = 0.3, 0.1, 0.8, 2.5
INTRO_EXIT_S = 0.3  # the scene after the intro starts under the intro's own fade-out
MIN_WORD_S = 0.06
ANCHOR_LEAD_S = 0.1  # the picture moves a touch before the word
INTRO = {  # beat times of scenes/hyperframes/intro/intro.html
    "short": {"dur": 1.5, "type": 0.08, "type_len": 0.5, "enter": 0.64, "sting": "intro-sting-short.wav", "sting_len": 0.86},
    "long": {"dur": 3.6, "type": 0.25, "type_len": 1.0, "enter": 1.4, "sting": "intro-sting.wav", "sting_len": 2.16},
}


class BuildError(RuntimeError):
    pass


def line_wav_name(line: str, voice: str = VOICE) -> str:
    """Same rule as voice/tts.py: keep both in step."""
    return hashlib.sha1(f"{voice}|{line}".encode()).hexdigest()[:16] + ".wav"


def _read_wav(path: Path) -> array.array:
    with wave.open(str(path), "rb") as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (1, 2, RATE):
            raise BuildError(f"{path}: can wav mono 16 bit {RATE} Hz")
        return array.array("h", w.readframes(w.getnframes()))


def speech_bounds(path: Path) -> tuple[float, float]:
    """Start and end of speech in seconds; silence is under about -42 dBFS in 20 ms windows."""
    data, step = _read_wav(path), RATE // 50
    loud = [i for i in range(0, len(data), step) if max(map(abs, data[i:i + step])) > 260]
    if not loud:
        raise BuildError(f"{path}: khong co tieng noi")
    return loud[0] / RATE, min(loud[-1] + step, len(data)) / RATE


def plan_timeline(scenes: list[Scene], lines_dir: Path) -> list[dict]:
    plan: list[dict] = []
    counts: dict[str, int] = {}
    t = 0.0
    for i, scene in enumerate(scenes):
        counts[scene.type] = counts.get(scene.type, 0) + 1
        n = counts[scene.type]
        entry = {"scene": scene, "id": scene.type if n == 1 else f"{scene.type}-{n}", "voice": None}
        if plan and plan[-1]["scene"].type == "intro":
            t -= INTRO_EXIT_S
        if scene.voiceover:
            wav = lines_dir / line_wav_name(scene.voiceover)
            if not wav.exists():
                raise BuildError(f"canh {scene.number}: chua thu giong ({wav.name})")
            a, b = speech_bounds(wav)
            lead = FIRST_LEAD_S if i == 0 else LEAD_S + (INTRO_EXIT_S if plan[-1]["scene"].type == "intro" else 0)
            tail = LAST_TAIL_S if i == len(scenes) - 1 else TAIL_S
            entry.update(wav=wav, cut=(a, b), voice=round(t + lead, 3), voice_end=round(t + lead + b - a, 3))
            dur = lead + b - a + tail + scene.hold_s
        elif scene.type == "intro":
            dur = INTRO[scene.slots.get("intro.mode", "long")]["dur"]
        else:
            raise BuildError(f"canh {scene.number} ({scene.type}) khong co voiceover")
        entry.update(start=round(t, 3), dur=round(dur, 3))
        plan.append(entry)
        t += round(dur, 3)
    return plan


def assemble(plan: list[dict], out: Path) -> None:
    total = plan[-1]["start"] + plan[-1]["dur"]
    track = array.array("h", bytes(2 * int(total * RATE)))
    for e in plan:
        if e["voice"] is None:
            continue
        data = _read_wav(e["wav"])[int(e["cut"][0] * RATE):int(e["cut"][1] * RATE)]
        at = int(e["voice"] * RATE)
        track[at:at + len(data)] = data
    with wave.open(str(out), "wb") as w:
        w.setparams((1, 2, RATE, 0, "NONE", ""))
        w.writeframes(track.tobytes())


def _norm(word: str) -> str:
    return re.sub(r"[^\w]", "", word.lower())


def _loose(word: str) -> str:
    """Whisper often gets the tone mark wrong: compare letters only."""
    plain = unicodedata.normalize("NFD", _norm(word).replace("đ", "d"))
    return "".join(c for c in plain if not unicodedata.combining(c))


_DIGITS = "không một hai ba bốn năm sáu bảy tám chín".split()


def number_words(n: int) -> str:
    """Vietnamese reading of 0..9999, as the scripts write numbers."""
    if n < 10:
        return _DIGITS[n]
    if n < 100:
        tens, unit = divmod(n, 10)
        head = "mười" if tens == 1 else f"{_DIGITS[tens]} mươi"
        tail = {0: "", 1: "một" if tens == 1 else "mốt", 5: "lăm"}.get(unit, _DIGITS[unit])
        return f"{head} {tail}".strip()
    if n < 1000:
        hundreds, rest = divmod(n, 100)
        tail = "" if not rest else f"lẻ {_DIGITS[rest]}" if rest < 10 else number_words(rest)
        return f"{_DIGITS[hundreds]} trăm {tail}".strip()
    thousands, rest = divmod(n, 1000)
    tail = "" if not rest else number_words(rest) if rest >= 100 else f"không trăm {number_words(rest) if rest >= 10 else 'lẻ ' + _DIGITS[rest]}"
    return f"{number_words(thousands)} nghìn {tail}".strip()


def _spell_out(heard: list[dict]) -> list[dict]:
    """Whisper writes "45%" where the script says "bốn mươi lăm phần trăm": split it into words over its time."""
    out = []
    for h in heard:
        m = re.fullmatch(r"\W*(\d{1,4})(%?)\W*", h["text"])
        if not m:
            out.append(h)
            continue
        parts = number_words(int(m[1])).split() + (["phần", "trăm"] if m[2] else [])
        step = (h["end"] - h["start"]) / len(parts)
        out += [{"text": p, "start": h["start"] + i * step, "end": h["start"] + (i + 1) * step} for i, p in enumerate(parts)]
    return out


def align(text: str, heard: list[dict], start: float, end: float) -> tuple[list[dict], float]:
    """Script words with times taken from the heard words; returns them and the share that matched."""
    words = [w for w in text.split() if _norm(w)]
    heard = _spell_out(heard)
    keys, heard_keys = [_loose(w) for w in words], [_loose(h["text"]) for h in heard]
    times: list[tuple[float, float] | None] = [None] * len(words)
    for block in difflib.SequenceMatcher(None, keys, heard_keys, autojunk=False).get_matching_blocks():
        for k in range(block.size):
            h = heard[block.b + k]
            times[block.a + k] = (max(start, h["start"]), min(end, h["end"]))
    matched = sum(t is not None for t in times)
    # A word squeezed to nothing (heard outside its own scene) would never show in the captions: spread it again.
    times = [t if t and t[1] - t[0] >= MIN_WORD_S else None for t in times]
    i = 0
    while i < len(times):  # spread an unmatched run over the gap, by word length
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(times) and times[j] is None:
            j += 1
        a = times[i - 1][1] if i else start
        b = max(a, times[j][0] if j < len(times) else end)
        sizes = [len(k) + 1 for k in keys[i:j]]
        if b - a < MIN_WORD_S * (j - i) and (i > 0 or j < len(times)):  # no room: share a heard neighbour's time
            if j == len(times):
                i -= 1
            times[i if j == len(times) else j] = None
            continue
        cursor = a
        for k, size in zip(range(i, j), sizes):
            step = (b - a) * size / sum(sizes)
            times[k] = (cursor, cursor + step)
            cursor += step
        i = j
    out, floor = [], start
    for w, (a, b) in zip(words, times):
        a = max(a, floor)
        b = max(b, a)
        floor = b
        out.append({"text": w, "start": round(a, 3), "end": round(b, 3)})
    return out, matched / len(words) if words else 1.0


def find_anchor(phrase: str, words: list[dict], since: int) -> tuple[int, int]:
    """(first, one past last) word index of the phrase, at or after `since`."""
    want = [k for k in map(_norm, phrase.split()) if k]
    keys = [_norm(w["text"]) for w in words]
    for i in range(since, len(keys) - len(want) + 1):
        if want and keys[i:i + len(want)] == want:
            return i, i + len(want)
    raise BuildError(f'tu neo "{phrase}" khong co trong loi doc (hoac sai thu tu)')


def resolve_slots(scene: Scene, words: list[dict], start: float, art: dict[str, str]) -> dict:
    """Host variables: anchors become seconds from the scene start, library ids become inline SVG."""
    def seconds(phrase, since):
        i, end = find_anchor(phrase, words, since)
        return round(max(0.0, words[i]["start"] - start - ANCHOR_LEAD_S), 3), end

    values = {}
    since = 0
    for name, value in scene.slots.items():
        if name == "board.items":
            value = [dict(item) for item in value]
            for item in value:
                if "at" in item:
                    item["at"], since = seconds(item["at"], since)
        elif name.endswith("_at"):
            value = str(seconds(value, 0)[0])
        elif name == "analogy.illustration":
            value = [art[a] for a in value]
        if isinstance(value, bool):
            value = "true" if value else "false"
        values[re.sub(r"[._]", "-", name)] = json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value
    return values


def _rename(text: str, kind: str, inst: str) -> str:
    if kind == inst:
        return text
    return re.sub(rf"(?<![\w-]){kind}-(?=[a-z])", f"{inst}-", text)


def instance_scene(source: str, kind: str, inst: str, width: int, height: int, dur: float) -> str:
    """A scene file whose ids, classes, variables and timeline key belong to this instance only."""
    s = _rename(source, kind, inst)
    s = s.replace(f'composition-id="{kind}"', f'composition-id="{inst}"').replace(f'__timelines["{kind}"]', f'__timelines["{inst}"]')
    s = re.sub(r'data-width="1080"(\s+)data-height="1920"', rf'data-width="{width}"\1data-height="{height}"', s, count=1)
    s, n = re.subn(rf'(id="{inst}-clip" class="clip" data-start="0" data-duration=")[0-9.]+"', rf'\g<1>{dur:g}"', s, count=1)
    if n != 1:
        raise BuildError(f"canh {kind}: khong thay #{kind}-clip")
    return s


def _attr(values: dict) -> str:
    return html.escape(json.dumps(values, ensure_ascii=False), quote=False).replace("'", "&#39;")


def _audio(aid: str, src: str, start: float, dur: float, track: int, volume: float, extra: str = "") -> str:
    return (f'      <audio id="{aid}" class="clip" src="assets/{src}" data-start="{start:g}" data-duration="{dur:g}" '
            f'data-track-index="{track}" data-volume="{volume:g}"{extra}></audio>\n')


def render_index(plan: list[dict], fmt: str, track: str, cues: list[dict], captions: list[dict], level: str = "") -> str:
    width, height = _FMT_SIZE[fmt]
    total = round(plan[-1]["start"] + plan[-1]["dur"], 3)
    size = f'data-width="{width}" data-height="{height}"'
    body = ""
    for e in plan:
        values = {_rename(k, e["scene"].type, e["id"]): v for k, v in e.get("values", {}).items()}
        body += (f'      <div id="{e["id"]}" data-composition-id="{e["id"]}" data-composition-src="{e["id"]}/{e["id"]}.html" '
                 f'data-start="{e["start"]:g}" data-duration="{e["dur"]:g}" data-track-index="1" data-track-kind="graphics" '
                 f"{size} data-variable-values='{_attr(values)}'></div>\n")
    if captions:
        body += ('      <div id="captions" data-composition-id="captions" data-composition-src="_kit/captions.html" '
                 f'data-start="0" data-duration="{total:g}" data-track-index="2" data-track-kind="captions" {size} '
                 f"data-variable-values='{_attr({'captions': json.dumps(captions, ensure_ascii=False)})}'></div>\n")
    body += _audio("voice", "voice.wav", 0, total, 10, 1)
    for e in plan:
        if e["scene"].type == "intro":
            beat, s = INTRO[e["scene"].slots.get("intro.mode", "long")], e["start"]
            body += _audio("intro-type", "sfx__foley__typing-loop__v1.wav", round(s + beat["type"], 3), beat["type_len"], 13, 0.55, ' data-fade-out="0.1"')
            body += _audio("intro-enter", "sfx__ui__click__v1.wav", round(s + beat["enter"], 3), 0.1, 14, 0.7)
            body += _audio("intro-sting", beat["sting"], round(s + beat["enter"] + 0.04, 3), beat["sting_len"], 15, 0.9, ' data-fade-out="0.4"')
    for i, cue in enumerate(cues):
        body += _audio(f"sfx-{i + 1}", cue["src"], cue["start"], cue["dur"], 16 + i, 0.6)

    s = _root_html(width, height).replace('<html lang="vi"', f'<html lang="vi" data-track="{track}"' + (f' data-level="{level}"' if level else ""), 1)
    s, n = re.subn(r'<div\s+id="root"[\s\S]*?></div>', lambda _: (
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{total:g}" {size}>\n{body}    </div>'), s, count=1)
    if n != 1:
        raise BuildError("khong thay #root trong khung index.html")
    return s


def _wav_seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return round(w.getnframes() / w.getframerate(), 3)


def _cues(plan: list[dict], assets: Path, by_id: dict) -> list[dict]:
    cues = []
    for e in plan:
        for raw in e["scene"].sound:
            asset, _, where = (part.strip() for part in raw.partition("@"))
            anchor = where.strip('"')
            offset = re.fullmatch(r"(\d+(?:\.\d+)?)(ms|s)", anchor)
            if offset:
                at = e["start"] + float(offset[1]) / (1000 if offset[2] == "ms" else 1)
            else:
                at = e["words"][find_anchor(anchor, e["words"], 0)[0]]["start"]
            src = LIBRARY / by_id[asset]["file"]
            shutil.copy2(src, assets / src.name)
            cues.append({"src": src.name, "start": round(at, 3), "dur": _wav_seconds(src)})
    return cues


def _write_durations(storyboard: Path, plan: list[dict]) -> None:
    real = iter(plan)
    text = re.sub(r"^- duration: .*$", lambda _: f"- duration: {next(real)['dur']:g}s",
                  storyboard.read_text(encoding="utf-8"), flags=re.M)
    storyboard.write_text(text, encoding="utf-8")


def build(production: Path, fmt: str) -> list[dict]:
    storyboard = production / f"STORYBOARD-{fmt}.md"
    parsed = parse_storyboard(storyboard)
    scenes = parsed.scenes
    if "hook.number" not in scenes[0].slots:
        scenes[0].slots.setdefault("hook.pose", "think")  # a hook without a number would leave the frame half empty
    project, assets = production / fmt, production / fmt / "assets"
    if not project.is_dir():
        raise BuildError(f"chua scaffold: {project}")
    width, height = _FMT_SIZE[fmt]
    by_id = {a["id"]: a for a in json.loads((LIBRARY / "index.json").read_text(encoding="utf-8"))["assets"]}

    script = production / "assets" / f"voice-{fmt}.txt"
    script.parent.mkdir(exist_ok=True)
    script.write_text("\n".join(s.voiceover for s in scenes if s.voiceover) + "\n", encoding="utf-8")
    lines_dir = production / "assets" / "lines"
    subprocess.run(["uv", "run", "python", "tts.py", str(script), str(lines_dir), "--lines", "--voice", VOICE],
                   cwd=VIDEO_ROOT / "voice", check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    plan = plan_timeline(scenes, lines_dir)
    before = _voice_stamp(assets / "voice.wav")
    assemble(plan, assets / "voice.wav")
    heard_file = assets / "transcript.json"
    if before != _voice_stamp(assets / "voice.wav") or not heard_file.exists():
        subprocess.run([*HF, "transcribe", "assets/voice.wav", "--model", "small", "--language", "vi"],
                       cwd=project, check=True, stdout=subprocess.DEVNULL)
    heard = json.loads(heard_file.read_text(encoding="utf-8"))
    heard = heard["words"] if isinstance(heard, dict) else heard

    words: list[dict] = []
    for e in plan:
        e["words"], e["match"] = [], 1.0
        if e["voice"] is not None:
            mine = [h for h in heard if e["voice"] - 0.2 <= (h["start"] + h["end"]) / 2 <= e["voice_end"] + 0.2]
            e["words"], e["match"] = align(e["scene"].voiceover, mine, e["voice"], e["voice_end"])
            words += e["words"]
    words = [{"id": f"w{i}", **w} for i, w in enumerate(words)]
    (assets / "words.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")

    for old in project.iterdir():
        if old.is_dir() and old.name not in ("_kit", "assets", ".hyperframes"):
            shutil.rmtree(old)
    shutil.copy2(SCENES / "_kit" / "captions.html", project / "_kit" / "captions.html")
    for name in ("kit.css", "transitions.js", "syntax.js"):
        shutil.copy2(SCENES / "_kit" / name, project / name)
    for e in plan:
        kind, slots = e["scene"].type, e["scene"].slots
        art = {a: (LIBRARY / by_id[a]["file"]).read_text(encoding="utf-8") for a in slots.get("analogy.illustration", [])}
        try:
            e["values"] = resolve_slots(e["scene"], e["words"], e["start"], art)
        except BuildError as exc:
            raise BuildError(f"canh {e['scene'].number}: {exc}") from exc
        if art:
            e["values"]["analogy-illustration"] = _rename(e["values"]["analogy-illustration"], kind, e["id"])
        folder = project / e["id"]
        folder.mkdir()
        source = (SCENES / kind / f"{kind}.html").read_text(encoding="utf-8")
        (folder / f"{e['id']}.html").write_text(
            instance_scene(source, kind, e["id"], width, height, e["dur"]), encoding="utf-8")

    for src in [LIBRARY / "sfx" / f"{n}.wav" for n in
                ("sfx__transition__whoosh__v1", "sfx__foley__typing-loop__v1", "sfx__ui__click__v1")] + [
                VIDEO_ROOT / "brand" / b["sting"] for b in INTRO.values()]:
        shutil.copy2(src, assets / src.name)
    for face in (VIDEO_ROOT / "brand" / "mascot").glob("*.svg"):
        shutil.copy2(face, assets / f"mascot-{face.name}")
    for pose in (VIDEO_ROOT / "brand" / "mascot" / "full").glob("*.svg"):
        shutil.copy2(pose, assets / f"mascot-full-{pose.name}")
    track = "/".join(production.resolve().relative_to(VIDEO_ROOT / "productions").parts[:-1])
    cues = _cues(plan, assets, by_id)
    (project / "index.html").write_text(
        render_index(plan, fmt, track, cues, words if fmt == "tiktok" else [], parsed.globals.get("level", "")), encoding="utf-8")
    _write_durations(storyboard, plan)
    return plan


def _voice_stamp(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest() if path.exists() else ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.build_project", description="Dung du an tu STORYBOARD-<fmt>.md")
    parser.add_argument("production", type=Path, help="thu muc video-engine/productions/<group>/<track>/<slug>")
    parser.add_argument("fmt", choices=sorted(_FMT_SIZE))
    args = parser.parse_args(argv)
    try:
        plan = build(args.production, args.fmt)
    except (OSError, KeyError, BuildError, subprocess.CalledProcessError) as exc:
        print(f"loi: {exc}", file=sys.stderr)
        return 2
    for e in plan:
        flag = "  <- nghe lai: whisper khop it" if e["match"] < 0.7 else ""
        print(f"{e['scene'].number:>3} {e['id']:<12} {e['start']:7.2f} +{e['dur']:5.2f}  khop {e['match']:.0%}{flag}")
    print(f"tong {plan[-1]['start'] + plan[-1]['dur']:.1f} s, {len(plan)} canh -> {args.production / args.fmt}/index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
