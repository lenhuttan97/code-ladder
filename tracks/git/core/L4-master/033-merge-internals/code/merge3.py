CONFLICT = object()


def merge_value(base, ours, theirs):
    """The whole idea of a three-way merge, for one value."""
    if ours == theirs:
        return ours
    if ours == base:
        return theirs
    if theirs == base:
        return ours
    return CONFLICT


def merge_files(base, ours, theirs):
    """Each side is {path: content}. A missing path means the file does not exist."""
    merged, conflicts = {}, []
    for path in sorted(base.keys() | ours.keys() | theirs.keys()):
        value = merge_value(base.get(path), ours.get(path), theirs.get(path))
        if value is CONFLICT:
            conflicts.append(path)
        elif value is not None:
            merged[path] = value
    return merged, conflicts
