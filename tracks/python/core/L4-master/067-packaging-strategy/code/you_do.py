def suggest(kind, has_poetry=False, needs_system_libraries=False):
    """Exercise 1: a starting point, not a law."""
    if needs_system_libraries:
        return "container or conda, plus a lock file inside"
    if kind == "script":
        return "uv run with inline metadata"
    if kind == "library":
        return "pyproject.toml with ranges, any build backend, lock only for CI"
    return "keep Poetry and its lock" if has_poetry else "uv with uv.lock"


if __name__ == "__main__":
    print(suggest("application"))
    print(suggest("application", has_poetry=True))
    print(suggest("library"))
