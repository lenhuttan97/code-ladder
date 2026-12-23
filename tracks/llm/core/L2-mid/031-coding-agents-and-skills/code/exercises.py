"""Solutions for the You Do exercises."""
from review import changed_lines


def changed_files(diff):
    return sorted({path for path, _, _ in changed_lines(diff)})


def diff_size(diff):
    """(lines added, lines removed)."""
    signs = [sign for _, sign, _ in changed_lines(diff)]
    return signs.count("+"), signs.count("-")


def new_dependencies(diff):
    """Lines added to requirements.txt."""
    return [text for path, sign, text in changed_lines(diff) if path == "requirements.txt" and sign == "+" and text]
