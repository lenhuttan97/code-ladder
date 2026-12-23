"""One chunk per "## " section."""
from pathlib import Path
from typing import NamedTuple


class Chunk(NamedTuple):
    source: str  # "file.md#Section"
    text: str  # document title, section title and body: what gets embedded


def load_chunks(folder):
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        title, *sections = path.read_text(encoding="utf-8").strip().split("\n## ")
        heading = title.splitlines()[0].removeprefix("# ")
        for section in sections:
            name, body = section.split("\n", 1)
            chunks.append(Chunk(f"{path.name}#{name}", f"{heading} > {name}\n{body.strip()}"))
    return chunks
