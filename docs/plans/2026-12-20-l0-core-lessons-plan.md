# Plan: L0 lessons for the core tracks

- Date: 2026-12-20
- Branch: `feat/l0-core-lessons`
- Lead: Claude Code (`t1c`). Workers: OpenCode `t1d`, `t1g` (via `hc`).
- Scope (Q, 2026-12-20):
  - `python/core` L0 001–011 (11 new lessons)
  - `java/core` L0 001–010 (10 new; 000 already exists)
  - `nodejs/javascript` L0 001–010 (10 new; `nodejs/core` has no L0)
  - `database/core` L0 001–006 (6 new)
  - `dsa/core` L0 000–007: review the 8 drafts and bring them to `verified`
  - `llm/core`: new L0 block 001–007 (approved by Q, see below)
- Each lesson is complete: `lesson.md`, `quiz.md`, `code/` with `run.sh` that
  prints `PASS`. Status `verified` only after `bash code/run.sh` passes.

## Progress

| Track | Research (books + current facts) | Lessons written | Verified by lead |
|---|---|---|---|
| python/core L0 | [x] | 11/11 | 11/11 |
| java/core L0 | [x] | 10/10 | 10/10 |
| nodejs/javascript L0 | [x] | 10/10 | 10/10 |
| database/core L0 | [x] | 6/6 | 6/6 |
| dsa/core L0 review | n/a (notes exist) | 8/8 | 8/8 |
| llm/core L0 | [x] | 12/12 | 9/12 (004, 010, 011 wait for a second reader) |

## Step 1 — Research before writing (per track)

Q's rule: read the books and update to current facts first, so each lesson
matches reality and is as up to date as possible.

1. Read `/home/tan-le/Documents/myBooks/notes/README.md`. Chapters listed in the
   "Covered" column are already read: reuse the notes file, do not reread.
2. Find the right chapters in `/home/tan-le/Documents/myBooks/catalog/INDEX.md`
   and `catalog/<group>/<book>.md`. Read only those chapters with
   `pdftotext -f <first> -l <last> -layout "<pdf>" -`.
3. Write paraphrased notes to `myBooks/notes/<book-slug>.md` (format: copy the
   header style of `notes/grokking-algorithms-1e.md`: book, edition, publisher
   URL, then `## Ch. N — title (pp. a–b)` with bullets, printed page numbers,
   and a list of the book's own analogies so lessons avoid reusing them).
   Add or update the book's row in `notes/README.md`. Never paste book text.
4. Check current facts on official sites and cite the URL: latest stable
   version, LTS status, install method, any changed syntax or default.
   Mark a claim you could not verify with `(UNVERIFIED)`.
5. Machine versions used to run `code/` (lessons must run on these):
   Python 3.14.4, OpenJDK 21.0.13, Node.js v22.24.0, uv 0.13.14.
   There is **no `sqlite3` CLI**: database lessons run SQL through Python's
   standard `sqlite3` module.

Books per track (all under `/home/tan-le/Documents/myBooks/`):

| Track | Books |
|---|---|
| python/core | `python/The Quick Python Book.pdf` (catalog `python/the-quick-python-book-2e.md`), `python/automate the boring stuff with python.pdf`, `python/Learn Python The Hard Way 3rd Edition.pdf`, `python/Coffee Break Python 50 Workouts...pdf` |
| java/core | `java/Think Java - Allen Downey, Chris Mayfield - 2nd ed 2020.pdf`, `java/Introduction to Programming Using Java - David J. Eck - 9.0 JavaFX Edition.pdf` (both CC BY-NC-SA; not in catalog yet, use the PDF outline: `pdftotext -l 15`) |
| nodejs/javascript | `nodejs/Eloquent Javascript A Modern Introduction to Programming.pdf` (check which edition: catalog has `eloquent-javascript-2e.md` and `-3e.md`) |
| database/core | no SQL beginner book; use https://sqlite.org/docs.html pages listed in the roadmap |
| llm/core | AI Fluency course PDFs (Anthropic Academy, Rick Dakan, Joseph Feller and Anthropic, CC BY-NC-SA 4.0) in `llm/anthropic-ai-fluency/` (summaries 1.2/1.3/1.5/1.8; the Framework PDF is NOT used (CC BY-NC-ND), DD1 and DD2 handouts, two vocabulary cheat sheets); `llm/AI Engineering - Building Applications with Foundation Models - Chip Huyen.pdf` ch. 1–2; `llm/Hands-On Large Language Models ...pdf` ch. 1–2; `llm/Build a Large Language Model (From Scratch) - Sebastian Raschka - 2025.pdf` ch. 1 |

## Step 2 — Write each lesson

Folder: `tracks/<group>/<track>/L0-beginner/<nnn>-<slug>/` with `<nnn>` and
`<slug>` exactly as in `roadmap/<group>/<track>.md`.

### lesson.md

- Copy `templates/lesson.md`. Front matter: `title` (Vietnamese), `track`,
  `level: L0`, `prereqs` (lesson folder paths, from the roadmap "Học trước"
  column), `status`, `scene3d: null`, `sources` (URL per line; for a book add a
  `# Title ed., ch. N, pp. a–b` comment, see
  `tracks/dsa/core/L0-beginner/002-stack-and-queue/lesson.md`), `video` nulls.
- Sections in this order: `# Mục tiêu`, `# Giải thích`, `# Ví dụ`,
  `# Lỗi hay gặp`, `# Tóm tắt`. 150–260 lines.
- Vietnamese with full diacritics. Code, identifiers, file names in English.
- L0 audience: total beginner. Explain each term the first time, use everyday
  examples (not the books' own analogies). Do not write the phrase "ví von";
  introduce an analogy with "Ví dụ", "Giống như là…", "Hãy tưởng tượng…".
- Every code block in `# Ví dụ` must exist as a file in `code/` and be run by
  `run.sh`. Show the expected output under each block.
- `# Lỗi hay gặp`: 3–5 real beginner mistakes, each with the wrong code, the
  real error message (copied from running it), and the fix.
- Facts that change over time (versions, LTS, release year) carry a source URL.

### quiz.md

- `# Quiz: <title>`, 8–12 numbered questions (recall + one "đoán output" +
  one "tìm lỗi"), then `<details><summary>Đáp án gợi ý</summary> ... </details>`.
  Model: `tracks/java/core/L0-beginner/000-what-is-java/quiz.md`.

### code/

- `run.sh`: `#!/usr/bin/env bash`, `set -euo pipefail`, `cd "$(dirname "$0")"`,
  runs every example, checks its output (`grep -q` / `[[ == ]]`), exits non-zero
  with `FAIL: ...` on mismatch, prints `PASS` last. Model:
  `tracks/java/core/L0-beginner/000-what-is-java/code/run.sh`. `chmod +x`.
- Programs that read input get it piped in by `run.sh` (no interactive wait).
- Python: standard library only. Java: one class per file, compile with
  `javac -d "$tmp"` into a `mktemp -d` folder (trap cleanup). JavaScript:
  `node file.js`, no npm packages. SQL: `.sql` files run by a short
  `run_sql.py` using `sqlite3` with an in-memory database.
- A deliberate error example (for `# Lỗi hay gặp`) lives in a file named
  `broken_*.py` / `Broken*.java` / `broken-*.js`; `run.sh` runs it and checks
  that it fails with the expected message.

### Theory lessons (DSA Part A, LLM L0)

These videos have no code. Add `code/` only where a tiny Python
standard-library demo makes the idea concrete (for example a word-counting
next-word guesser). A theory lesson without `code/` becomes `verified` when
every fact is checked against its cited source and the lead has reviewed it.

## Teaching quality (Q, 2026-12-20: use the teaching skills)

Permanent version for all future lessons: `docs/lesson-workflow.md`.

Workers read these skill files before writing a lesson (OpenCode cannot load
them as skills; read the `SKILL.md` and apply its principles):

- `/home/tan-le/.claude/plugins/synced/62581eef-1b45-4929-ac95-d0d97087071f_4ac993b2-b23e-4a21-9bf8-531e4f9935b0/97fb2122-a99a-4350-a061-a4db6c983ba6/skills/explicit-instruction/explicit-instruction-sequence-builder/SKILL.md`
- `/home/tan-le/.claude/plugins/synced/62581eef-1b45-4929-ac95-d0d97087071f_4ac993b2-b23e-4a21-9bf8-531e4f9935b0/97fb2122-a99a-4350-a061-a4db6c983ba6/skills/memory-learning-science/cognitive-load-analyser/SKILL.md`
- `/home/tan-le/.claude/plugins/synced/62581eef-1b45-4929-ac95-d0d97087071f_4ac993b2-b23e-4a21-9bf8-531e4f9935b0/97fb2122-a99a-4350-a061-a4db6c983ba6/skills/memory-learning-science/retrieval-practice-generator/SKILL.md`
- `/home/tan-le/.claude/plugins/synced/62581eef-1b45-4929-ac95-d0d97087071f_4ac993b2-b23e-4a21-9bf8-531e4f9935b0/97fb2122-a99a-4350-a061-a4db6c983ba6/skills/ai-learning-science/erroneous-example-designer/SKILL.md`
- `/home/tan-le/.claude/plugins/synced/62581eef-1b45-4929-ac95-d0d97087071f_4ac993b2-b23e-4a21-9bf8-531e4f9935b0/97fb2122-a99a-4350-a061-a4db6c983ba6/skills/memory-learning-science/worked-example-fading-designer/SKILL.md`

Checklist the lead uses to accept a lesson:

1. **Mục tiêu**: 3–5 success criteria written as "Sau bài này, người học
   làm được …" with observable verbs (chạy, viết, giải thích, sửa).
2. **Giải thích**: opens with a short review of the prerequisite lesson
   (1–3 lines) and why this topic matters; then new material in small steps,
   one new idea per subsection; every new term defined on first use. At most
   about 4 new ideas per lesson (cognitive load); split anything bigger.
3. **I Do → We Do → You Do** inside `# Ví dụ`:
   - Ví dụ mẫu (I Do): a complete worked example with the reasoning at each
     decision ("Vì sao viết thế này?"), not only the code.
   - Cùng làm (We Do): a second example where part of the code is left for
     the reader with a hint, then the answer (completion problem, faded
     worked example).
   - Tự làm (You Do): 3–4 short exercises ordered from close-to-example to
     varied; solutions live in `code/` and are checked by `run.sh`.
4. **Explanation sits next to the code** it describes (no split attention):
   comments or a sentence right under the block, expected output right below.
5. **Lỗi hay gặp** follows the erroneous-example pattern: wrong code → real
   error message → why it happens → fix; each targets a real misconception.
6. **Tóm tắt**: 3–6 bullets the learner can recall, plus one line linking to
   the next lesson.
7. **quiz.md** (retrieval practice): mostly free recall and cued recall
   (explain, fill in the blank, predict the output, find and fix the bug);
   at most 2 multiple-choice; at least 2 questions aimed at the lesson's
   misconceptions; no question answerable from its own wording. Answers in
   `<details>` with key points and the common wrong answer.

## Step 3 — Report and review

- Worker: after each batch, run `bash code/run.sh` for every lesson in it,
  then `hc send t1c "<track> <nnn>–<nnn> done: <PASS list>; notes: <files>"`.
  If stuck, send the blocker. Do not commit, do not edit files outside the
  batch's lesson folders and the listed `myBooks/notes/` files.
- Lead: rerun `run.sh`, read lesson and quiz, check facts and Vietnamese, then
  tick this table. Three failed attempts on one task go to a Sonnet subagent.

## LLM L0 (approved by Q, 2026-12-20)

Seven lessons 001–007, table in `roadmap/llm/core.md` section L0. The old
L1–L4 lessons were renumbered 001–032 → 008–039 (no lesson folders existed).
The lessons teach the AI Fluency 4D framework (Delegation, Description,
Discernment, Diligence): paraphrase it, credit "Rick Dakan, Joseph Feller and
Anthropic, CC BY-NC-SA 4.0" in `sources`, never copy the handouts' text or
examples.

## Deviations and follow-ups (2026-12-20)

- Workers `t1d` and `t1g` hit the daily free-model limit; the lead finished
  database 004–006 round 2, the dsa review and all of llm L0 directly.
- llm L0 001–007 stay `draft`: written by the lead from the CC BY-NC-SA
  summaries, handouts and cheat sheets, no independent review yet. They are
  113–150 lines (theory lessons); only 002 has code. Book chapters under
  `sources` are marked "chưa đối chiếu số trang".
- `Framework_for_AI_Fluency_V_1.5.pdf` in the library is v1.1 under CC BY-NC-ND
  4.0 (no derivatives): it is not used as a source (roadmap updated).
- python 001–011 and java 001–009 were written under an older, looser
  standard: python We Do exercises are not faded skeletons; some java
  "Lỗi hay gặp" items have no real error output. Retrofit is a follow-up.
- `java/core` 000: the phrase "Ví von" was replaced by "Giống như là", "Có thể hiểu là" and "Ví dụ" in
  `lesson.md` (5 places). The YouTube and TikTok scripts under
  `video-engine/productions/java/core/000-what-is-java/` already avoided the
  phrase and every fact is unchanged, so they were checked, not rewritten.

## Update 2026-12-22: llm/core L0 follows the new roadmap

- The seven old lessons became nine: 001–003 kept their number, 004 → 005,
  005 → 007, 006 split into 008 and 009, 007 → 012, and the Delegation part
  became 006 `dividing-work-with-ai`.
- Only 005 `ai-fluency-4d` still adapts AI Fluency (CC BY-NC-SA 4.0). The
  others were rewritten from the sources listed in `roadmap/llm/core.md`.
- All nine stay `draft` until they are reviewed. Not written yet: 004
  `choosing-ai-tools`, 010 `what-is-ai-agent`, 011 `what-is-mcp`. Lessons 005
  and 012 already list 004 in `prereqs`.

## Update 2026-12-22: python/core L0 follows the new roadmap

- The L0 list (001–011) did not change. References to later lessons now use the
  new numbers (`virtualenv-and-pip` 022, `uv-basics` 023, `type-hints` 038), and
  lessons 006, 008, 010 and 011 point to `exceptions` 016,
  `tuples-dicts-sets` 013, `sorting-with-key` 015 and `modules-and-stdlib` 017.
- The We Do part of all 11 lessons is now a faded skeleton with `____` blanks.
  This closes the python half of the retrofit follow-up above; the java half is
  still open.
- Content fixes: the `sort()` example in 010 starts from an unsorted list, the
  slice example in 005 returns part of the string, and 006 no longer says that
  `if` teaches how to validate numeric input.

## Update 2026-12-22: dsa/core L0 examples completed

- The new roadmap keeps every L0 lesson (000–007) and only changes its sources,
  so no lesson was added or renumbered.
- All 8 lessons now have the three-part `# Ví dụ`: a worked example (I Do) with
  a reason for each step, a completion task with `____` blanks (We Do), and the
  existing paper exercises (You Do). Every number in the new examples was
  checked with a script.
- Goals that started with "Hiểu" or "Biết" now use observable verbs.
- Book names stay in `sources` only; the lesson text does not name a book.

## Update 2026-12-22: java/core L0 follows the new roadmap

- The L0 list (000–010) did not change. Lesson 002 now covers the compact
  `main` of Java 25 (JEP 512), as the roadmap asks; it cannot run on the JDK 21
  used here, so it is not in `run.sh`.
- The We Do part of 001–010 is a skeleton with more than one blank and hints
  that do not give the answer. This closes the java half of the retrofit
  follow-up. Every full code block now matches a file in `code/`.
- Fixed facts: IntelliJ IDEA has one installer since 2025.3, Adoptium still
  ships a JRE, `for-each` does not accept a `String`, and `split` is new in 010.
- The compiler and runtime messages under "Lỗi hay gặp" that could be
  reproduced with a short program were run on JDK 21 and corrected.
- 000 is `scripted` and was not changed. L1 019 was not reviewed.

## Update 2026-12-22: nodejs/javascript L0 follows the new roadmap

- The L0 list (001–010) did not change. 001 now covers the short Node.js
  install.
- The We Do parts are skeletons whose hints do not give the answer. 010 uses a
  different program (`we_do_bill.js`) instead of a copy of the worked example.
- Fixed facts: `**` binds tighter than `* / %`, assignment does not create a
  variable, `const` and `let` both reject a second declaration, reading a
  property fails only on `null`/`undefined`, and the output of `chuoiDai` is 18.
- Solutions that did not match the exercise text were corrected (002 `you_do_1`
  and `you_do_2`, 008 `you_do_4`, 009 `you_do_4`, 010 missing-argument checks).
- Quiz questions no longer mark which ones are misconceptions, and repeated
  questions were replaced.
- javascript.info and Eloquent JavaScript have NonCommercial licenses, so they
  are used to check facts only (noted in the roadmap).

## Update 2026-12-22: database/core L0 follows the new roadmap

- The L0 list (001–006) did not change. All six lessons were rewritten so each
  query sits next to its own output, and every printed result was generated by
  running the files.
- The We Do parts used to repeat the worked example (003 had no blanks at all).
  They now use a different task with hints that do not give the answer.
- Fixed: wrong row counts in 006, a quiz question with two correct options in
  005, an offset example whose output did not match its file, error messages in
  003 that did not match the runner, and money stored as `REAL`.
- Added the short PostgreSQL and MySQL notes the roadmap asks for: type checks
  (002), `LIKE` and letter case (004), position of `NULL` when sorting (005).

## Update 2026-12-22: llm/core L0 completed

- Written: 004 `choosing-ai-tools`, 010 `what-is-ai-agent`, 011 `what-is-mcp`.
  They stay `draft` until someone other than the author reviews them.
- 001–003, 005–009 and 012 were reviewed and their main claims checked against
  the cited pages, so they are `verified`.
- Lesson 005 keeps its CC BY-NC-SA 4.0 notice and must not be monetized.

## Update 2026-12-22: remaining L0 lessons completed

- Written and `verified`: `git/core` 001–006, `queue/core` 001–006,
  `react/core` 001–007. Every track that has an L0 level is now complete.
- `git/core#001` and `queue/core#005` are theory lessons without `code/`.
- React L0 pages are checked in a headless Chromium or Chrome by `check.py`
  (Python standard library); set `BROWSER_BIN` when the browser is not on PATH.
- `llm/core` 004, 010, 011 were reviewed by a second agent and are `verified`.
  The OWASP page cited in 010 refused the automated check (HTTP 403).
- The new lessons were written and checked by one agent; GitHub steps that need
  an account (`git/core#005`) follow the official docs and were not run.
