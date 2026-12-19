"""Xuat phu de .srt tu danh sach tu co thoi gian (captions cua HyperFrames).

Video dai khong dot phu de vao hinh: file .srt di kem de tai len khi dang.
Dau vao: file JSON [{text, start, end}] hoac index.html co host captions.
"""

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_MAX_CHARS = 42  # YouTube/Netflix line length guideline
_MAX_GAP_S = 0.6
_SENTENCE_END = (".", "?", "!", "…")


@dataclass
class Cue:
    start: float
    end: float
    text: str


def build_cues(words: list[dict], max_chars: int = _MAX_CHARS) -> list[Cue]:
    cues: list[Cue] = []
    current: list[dict] = []

    def flush():
        if current:
            cues.append(Cue(current[0]["start"], current[-1]["end"],
                            " ".join(w["text"] for w in current)))
            current.clear()

    for word in words:
        if current:
            longer = len(" ".join(w["text"] for w in current)) + 1 + len(word["text"])
            paused = word["start"] - current[-1]["end"] > _MAX_GAP_S
            if longer > max_chars or paused:
                flush()
        current.append(word)
        if word["text"].endswith(_SENTENCE_END):
            flush()
    flush()
    return cues


def _timestamp(seconds: float) -> str:
    ms = round(seconds * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def to_srt(cues: list[Cue]) -> str:
    blocks = [f"{i}\n{_timestamp(c.start)} --> {_timestamp(c.end)}\n{c.text}\n"
              for i, c in enumerate(cues, 1)]
    return "\n".join(blocks)


def words_from_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".html":
        return json.loads(text)
    m = re.search(r"data-composition-id=\"captions\"[^>]*?data-variable-values='([^']*)'", text)
    if not m:
        raise RuntimeError(f"khong thay host captions trong {path}")
    return json.loads(json.loads(html.unescape(m.group(1)))["captions"])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="video_tools.srt",
                                     description="Xuat phu de .srt tu captions")
    parser.add_argument("src", help="words JSON hoac index.html cua HyperFrames")
    parser.add_argument("dst", help="file .srt dau ra")
    args = parser.parse_args(argv)
    try:
        cues = build_cues(words_from_file(Path(args.src)))
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        print(f"loi: {exc}", file=sys.stderr)
        return 2
    Path(args.dst).write_text(to_srt(cues), encoding="utf-8")
    print(f"{len(cues)} cue -> {args.dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
