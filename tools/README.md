# tools

Scripts used to write the lessons. Run them from the repo root. `lesson-rest/`
is the main set: extend it, do not add another set. Index of all tools and
media: `INDEX.md` at the repo root.

| Folder | Use |
|---|---|
| `lesson-rest/` | Newest set, any level: build, check, lint, accept. Start with its `README.md` |
| `lesson-l2/` | L2 lessons: `mk.py`, `check.sh`, `dk.sh` (Docker), Django helpers |
| `lesson-l3/` | `fetch.sh` downloads Maven and a Python environment for L3 (about 226 MB, gitignored) |
| `lesson-l4/` | L4 lessons: `mk.py`, `check.sh`, snapshot scripts |

`src/` in each folder holds the lesson sources that `mk.py` turns into
`lesson.md` and `quiz.md`. A lesson may have been edited after it was built:
run `git diff` after a rebuild before you keep the result.
