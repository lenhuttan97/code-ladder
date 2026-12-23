"""Three ways to cut the documents in docs/."""
from pathlib import Path

DOCS = Path(__file__).with_name("docs")


def documents():
    return {path.name: path.read_text(encoding="utf-8") for path in sorted(DOCS.glob("*.md"))}


def by_chars(text, size, overlap=0):
    """Fixed windows of `size` characters; each repeats the last `overlap` characters of the one before."""
    step = size - overlap
    return [text[start : start + size] for start in range(0, len(text) - overlap, step)]


def by_paragraphs(text, size):
    """Join whole paragraphs while the chunk stays within `size` characters."""
    chunks = []
    for paragraph in text.strip().split("\n\n"):
        if chunks and len(chunks[-1]) + len(paragraph) + 2 <= size:
            chunks[-1] += "\n\n" + paragraph
        else:
            chunks.append(paragraph)
    return chunks


def by_sections(text):
    """One chunk per "## " section, headed by the document title and the section title."""
    title, *sections = text.strip().split("\n## ")
    heading = title.splitlines()[0].removeprefix("# ")
    chunks = [title]
    for section in sections:
        name, body = section.split("\n", 1)
        chunks.append(f"{heading} > {name}\n{body.strip()}")
    return chunks


STRATEGIES = {
    "100 ký tự": lambda text: by_chars(text, 100),
    "200 ký tự": lambda text: by_chars(text, 200),
    "200 + gối 50": lambda text: by_chars(text, 200, 50),
    "400 ký tự": lambda text: by_chars(text, 400),
    "800 ký tự": lambda text: by_chars(text, 800),
    "đoạn văn ≤ 400": lambda text: by_paragraphs(text, 400),
    "theo mục": by_sections,
    "mục, bỏ tiêu đề": lambda text: [chunk.split("\n", 1)[1] for chunk in by_sections(text)],
}


def chunks_for(strategy):
    """(file, chunk text) for every document."""
    return [(name, chunk) for name, text in documents().items() for chunk in STRATEGIES[strategy](text)]
