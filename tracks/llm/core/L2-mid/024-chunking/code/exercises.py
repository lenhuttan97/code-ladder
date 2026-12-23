"""Solutions for the You Do exercises."""
import re


def by_sentences(text, size):
    """Join whole sentences while the chunk stays within `size` characters."""
    chunks = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        if chunks and len(chunks[-1]) + len(sentence) + 1 <= size:
            chunks[-1] += " " + sentence
        else:
            chunks.append(sentence)
    return chunks


def lost_fragments(chunks, fragments):
    """Fragments that no single chunk holds completely."""
    return [f for f in fragments if not any(f in chunk for chunk in chunks)]


def with_sentence_overlap(chunks):
    """Each chunk after the first starts with the last sentence of the one before."""
    last = [re.split(r"(?<=[.!?])\s+", chunk)[-1] for chunk in chunks]
    return chunks[:1] + [f"{previous} {chunk}" for previous, chunk in zip(last, chunks[1:])]
