# module: a tiny resolver. Real ones do the same search with far better shortcuts.
INDEX = {
    "web": {(1, 0): {"http": ((1, 0), (2, 0))}, (2, 0): {"http": ((2, 0), (3, 0))}},
    "report": {(1, 0): {"http": ((1, 0), (2, 0))}},
    "http": {(1, 4): {}, (1, 5): {}, (2, 0): {}},
}


def resolve(wanted, index, chosen=None):
    """`wanted` is [(name, lowest, below)]. Return {name: version}, or None when nothing fits."""
    chosen = chosen or {}
    if not wanted:
        return chosen
    (name, low, below), *rest = wanted
    if name in chosen:
        return resolve(rest, index, chosen) if low <= chosen[name] < below else None
    for version in sorted(index[name], reverse=True):
        if low <= version < below:
            needs = [(other, *limits) for other, limits in index[name][version].items()]
            found = resolve(rest + needs, index, chosen | {name: version})
            if found:
                return found
    return None
