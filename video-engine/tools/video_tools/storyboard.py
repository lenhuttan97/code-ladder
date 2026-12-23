"""Parse a HyperFrames-style STORYBOARD.md into an engine-neutral Storyboard.

Frontmatter (YAML-ish block between ``---`` markers) holds globals:
format, lesson, level, catalog_version.  Each scene is an
``## Scene N — Title`` (or ``## Frame N — Title``) section whose ``- key: value``
bullets become fields.  ``slots`` is parsed with json.loads.  No HTML/CSS/JS
is read or produced here — the format is engine-neutral.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Scene:
    number: int
    title: str
    type: str
    duration_s: float
    slots: dict = field(default_factory=dict)
    beats: list[str] = field(default_factory=list)
    sound: list[str] = field(default_factory=list)
    slots_invalid: bool = False
    voiceover: str = ""
    hold_s: float = 0.0


@dataclass
class Storyboard:
    globals: dict
    scenes: list[Scene]


_HEADING = re.compile(r"^##\s+(?:Scene|Frame)\s+(\d+)\s*—\s*(.+?)\s*$", re.M)


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            block = text[4:end]
            rest = text[end + 5 :]
            globals_: dict = {}
            for line in block.splitlines():
                line = line.strip()
                if not line or ":" not in line:
                    continue
                key, val = line.split(":", 1)
                globals_[key.strip()] = _strip_quotes(val)
            return globals_, rest
    return {}, text


def _parse_duration(value: str) -> float:
    value = _strip_quotes(value).strip()
    if value.endswith("s"):
        value = value[:-1]
    return float(value)


def _parse_beats(value: str) -> list[str]:
    beats: list[str] = []
    for part in value.split(";"):
        part = part.strip()
        if not part:
            continue
        m = re.match(r'^"([^"]*)"\s*→\s*(.+)$', part)
        if m:
            beats.append(f'{m.group(1)} → {m.group(2).strip()}')
        else:
            beats.append(part)
    return beats


def _parse_sound(value: str) -> list[str]:
    return [p.strip() for p in value.split(";") if p.strip()]


def _parse_scene_body(number: int, title: str, body: str) -> Scene:
    fields: dict = {}
    slots: dict = {}
    slots_invalid = False
    beats: list[str] = []
    sound: list[str] = []
    for line in body.splitlines():
        line = line.rstrip()
        if not line.startswith("- "):
            continue
        kv = line[2:]
        if ":" not in kv:
            continue
        key, val = kv.split(":", 1)
        key = key.strip()
        val = val.strip()
        if key == "slots":
            if val:
                try:
                    slots = json.loads(val)
                except json.JSONDecodeError:
                    slots = {}
                    slots_invalid = True
            else:
                slots = {}
        elif key == "beats":
            beats = _parse_beats(val)
        elif key == "sound":
            sound = _parse_sound(val)
        elif key == "duration":
            fields["duration_s"] = _parse_duration(val)
        else:
            fields[key] = _strip_quotes(val)
    return Scene(
        number=number,
        title=title,
        type=fields.get("type", ""),
        duration_s=fields.get("duration_s", 0.0),
        slots=slots,
        beats=beats,
        sound=sound,
        slots_invalid=slots_invalid,
        voiceover=fields.get("voiceover", ""),
        hold_s=_parse_duration(fields.get("hold", "0")),
    )


def parse_storyboard(path: Path | str) -> Storyboard:
    text = Path(path).read_text(encoding="utf-8")
    globals_, rest = _parse_frontmatter(text)
    matches = list(_HEADING.finditer(rest))
    scenes: list[Scene] = []
    for idx, m in enumerate(matches):
        number = int(m.group(1))
        title = m.group(2).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(rest)
        scenes.append(_parse_scene_body(number, title, rest[start:end]))
    return Storyboard(globals=globals_, scenes=scenes)
