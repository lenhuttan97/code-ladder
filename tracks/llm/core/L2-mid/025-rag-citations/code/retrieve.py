"""Section chunks (lesson 024) ranked with recorded e5 vectors."""
import json
from pathlib import Path

HERE = Path(__file__).parent


def chunks():
    """(source label, text) for every "## " section of every document."""
    result = []
    for path in sorted((HERE / "docs").glob("*.md")):
        title, *sections = path.read_text(encoding="utf-8").strip().split("\n## ")
        heading = title.splitlines()[0].removeprefix("# ")
        result.append((heading, title.split("\n", 1)[1].strip()))
        for section in sections:
            name, body = section.split("\n", 1)
            result.append((f"{heading} > {name}", body.strip()))
    return result


def passage(chunk):
    source, text = chunk
    return f"passage: {source}\n{text}"


def search(question, k=3):
    """The k best (score, source, text). Only questions recorded in vectors.json can be searched."""
    vectors = json.loads((HERE / "vectors.json").read_text(encoding="utf-8"))["vectors"]
    query = vectors["query: " + question]
    scored = [(sum(a * b for a, b in zip(query, vectors[passage(c)], strict=True)), *c) for c in chunks()]
    return sorted(scored, reverse=True)[:k]
