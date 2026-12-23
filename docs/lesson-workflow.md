# Lesson workflow

How every lesson in `tracks/` is researched, written and accepted, by the lead
(Claude Code) and by workers (OpenCode via `hc`). Rules in `AGENTS.md`
("Lesson rules") point here.

## 1. Research before writing

Each lesson has to match reality and be as current as possible. Read `INDEX.md`
first for the lesson tools and templates to reuse.

1. Check the book notes first: `~/Documents/myBooks/notes/README.md`. Reuse
   chapters already covered; do not reread them.
2. Find new chapters in `~/Documents/myBooks/catalog/INDEX.md`, read only those
   (`pdftotext -f <first> -l <last> -layout "<pdf>" -`), and append paraphrased
   notes (book, edition, chapter, printed page, the book's own analogies to
   avoid) to `myBooks/notes/<book-slug>.md`; update the README row.
   Never copy book text into the repo or videos.
3. Check current facts on the official site (latest version, LTS, install
   method, changed syntax or defaults) and cite the URL. Mark anything not
   verified with `(UNVERIFIED)`.
4. Code must run on the machine's installed versions; check them with
   `python3 --version`, `java -version`, `node --version` before writing.

## 2. Teaching skills (always)

Write and review every lesson with these skills from `education-agent-skills`:

| Skill | Used for |
|---|---|
| `explicit-instruction-sequence-builder` | I Do / We Do / You Do structure of `# Ví dụ` |
| `cognitive-load-analyser` | small steps, few new ideas per lesson, no split attention |
| `worked-example-fading-designer` | worked example, then completion problem, then exercises |
| `erroneous-example-designer` | `# Lỗi hay gặp` |
| `retrieval-practice-generator` | `quiz.md` |
| `humanizer` (`.claude/skills/humanizer/`) | final prose pass on `lesson.md` and `quiz.md`: strip AI tells |

- Claude Code: load each with the `Skill` tool
  (`education-agent-skills:<name>`).
- OpenCode workers cannot load plugin skills: read the `SKILL.md` directly.
  Find it with
  `find ~/.claude/plugins/synced -path '*/skills/*/<name>/SKILL.md'`.
- When the lead hands a lesson task to a worker, the task names these skills.
- `humanizer` is a project skill (`.claude/skills/humanizer/SKILL.md`): workers read it by path. It is written for English. For Vietnamese prose, apply its ideas (empty openers and closers, forced triples, inflated claims, filler) and keep its "What to protect" rules; do not translate English idioms. Never change code, numbers or quoted text.

## 3. Acceptance checklist

The lead accepts a lesson only when all of these hold:

1. **Mục tiêu**: 3–5 success criteria, "Sau bài này, người học làm được …",
   with observable verbs (chạy, viết, giải thích, sửa).
2. **Giải thích**: a 1–3 line review of the prerequisite lesson and why the
   topic matters; then small steps, one new idea per subsection, every term
   defined on first use; about 4 new ideas at most (split bigger topics).
3. **`# Ví dụ` in three parts**:
   - Ví dụ mẫu (I Do): a complete worked example with the reasoning at each
     decision, not only the code.
   - Cùng làm (We Do): part of the code left for the reader with a hint, then
     the answer.
   - Tự làm (You Do): 3–4 short exercises from close-to-example to varied;
     solutions in `code/`, checked by `run.sh`.
4. **No split attention**: the explanation and the expected output sit right
   under the code they describe.
5. **Lỗi hay gặp**: wrong code → real error message (from running it) → why →
   fix; each one targets a real beginner misconception.
6. **Tóm tắt**: 3–6 bullets to recall, plus one line pointing to the next
   lesson.
7. **quiz.md**: mostly free and cued recall (explain, fill in, predict the
   output, find and fix the bug); at most 2 multiple-choice; at least 2
   questions on the lesson's misconceptions; none answerable from its own
   wording; answers in `<details>` with key points and the common wrong answer.
8. **Language**: Vietnamese with full diacritics; code and identifiers in
   English; no phrase "ví von".
9. **Runs**: `bash code/run.sh` prints `PASS` (lessons without `code/`:
   every fact checked against its cited source).
10. **No stray text**: no words from other scripts (CJK, Thai, Korean,
    Cyrillic), which free models sometimes insert. Check with
    `grep -rnP '[\x{0E00}-\x{0E7F}\x{AC00}-\x{D7AF}\x{3040}-\x{30FF}\x{4E00}-\x{9FFF}\x{0400}-\x{04FF}]' <lesson folder>`;
    no leftover files in `code/` that `run.sh` and `lesson.md` do not use.

## 4. Lead and worker loop

1. Lead gives the worker one batch (3–4 lessons) with exact paths, the
   research step, the skills above and the report command.
2. Worker writes, runs every `run.sh`, reports with `hc send <lead-id>`.
3. Lead reruns `run.sh`, reviews against the checklist, then:
   - pass: sets `status: verified`, ticks the plan, tells Q, gives the next
     batch until the request is done;
   - fail: sends the worker exact fixes. A task that fails three times goes to
     a Sonnet subagent.
