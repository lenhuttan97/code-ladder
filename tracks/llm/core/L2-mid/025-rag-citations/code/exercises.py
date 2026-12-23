"""Solutions for the You Do exercises."""
import re


def refs_in_order(answer):
    """Cited numbers in order of first appearance."""
    return list(dict.fromkeys(int(n) for n in re.findall(r"\[(\d+)\]", answer)))


def footnotes(answer, hits):
    """The answer followed by one "[n] source" line per cited document."""
    lines = [f"[{i}] {hits[i - 1][1]}" for i in refs_in_order(answer)]
    return "\n".join([answer, *lines])


def numbers_not_in_sources(answer, hits):
    """Numbers stated by the answer that appear in none of the documents it cites."""
    cited = " ".join(hits[i - 1][2] for i in refs_in_order(answer))
    stated = re.findall(r"\d+(?:\.\d+)*", re.sub(r"\[\d+\]", "", answer))
    known = set(re.findall(r"\d+(?:\.\d+)*", cited))
    return [n for n in stated if n not in known]
