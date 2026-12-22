# Plan: L1 lessons for every track

- Date: 2026-12-22
- Branch: `feat/l1-core-lessons`, worktree `.claude/worktrees/l1-core-lessons`
- Scope (Q, 2026-12-22): every L1 lesson in `roadmap/`, 178 lessons in 22
  tracks. Two existed before this plan: `dsa/core#018`, `java/core#019`.
- How a lesson is researched, written and accepted: `docs/lesson-workflow.md`.
  Lesson names, goals and sources: `roadmap/<group>/<track>.md`.

## Order

A lesson is written after the lessons it lists as prerequisites, so the tracks
fall into four waves.

| Wave | Tracks (L1 lessons) | Total | Waits for |
|---|---|---|---|
| 1 | `python/core` 18, `java/core` 14, `database/core` 9, `dsa/core` 21 | 62 | nothing |
| 2 | `nodejs/javascript` 9, `java/spring` 6, `java/spring-boot` 5, `database/redis` 5, `llm/core` 9 | 34 | wave 1; the JavaScript L0 commit; `llm/core` L0 review and its missing 004, 010, 011 |
| 3 | `git/core` 8, `queue/core` 6, `queue/rabbitmq` 5, `queue/kafka` 5 | 24 | L0 of `git/core` and `queue/core` (6 lessons each, not written) |
| 4 | `nodejs/core` 12, `nodejs/express` 5, `python/fastapi` 7, `python/django` 7, `database/postgresql` 5, `database/mysql` 5, `react/core` 7, `react-native/core` 7, `react-native/expo` 3 | 58 | L2 lessons of their core tracks (for example `nodejs/javascript#024`, `#026`, `#030`; `python/core#038`, `#039`; `database/core#020`); `react/core` also waits for its L0 |

`nodejs/nestjs` and `react/nextjs` start at L2 and have no L1 lessons.

## Progress

| Track | Written | Verified |
|---|---|---|
| python/core | 18/18 | 18/18 |
| java/core | 14/14 | 14/14 |
| database/core | 9/9 | 9/9 |
| dsa/core | 21/21 | 21/21 |
| nodejs/javascript | 9/9 | 9/9 |
| git/core | 8/8 | 8/8 |
| queue/core | 6/6 | 6/6 |
| nodejs/core | 12/12 | 12/12 |
| database/postgresql | 5/5 | 5/5 |
| database/mysql | 5/5 | 5/5 |
| rest of waves 2–4 | 0/71 | 0/71 |

Next: `database/redis` 001–005 (image `redis:8`, 8.12.2; `redis-py` is not in the
local `ladder-*` images, so 004 and 005 need it installed).

### python/core batches

- [x] 012 `functions`, 013 `tuples-dicts-sets`, 014 `scope-and-lambda`,
  015 `sorting-with-key`
- [x] 016 `exceptions`, 017 `modules-and-stdlib`, 018 `project-contact-book`
- [x] 019 `file-io`, 020 `csv-and-json`, 021 `datetime-zoneinfo`
- [x] 022 `virtualenv-and-pip`, 023 `uv-basics`, 024 `project-expense-report`
- [x] 025 `http-requests`, 026 `debugging`
- [x] 027 `classes`, 028 `inheritance`, 029 `project-bank-accounts`

## Conventions for L1

- `code/`: each `<name>.py` has a `<name>.expected` file with its full output.
  `broken_*.py` must fail, and its `.expected` file holds the last line of the
  error. `wrong_*.py` runs but shows a wrong result on purpose. `<name>.input`
  is typed input, `<name>.args` is command-line arguments. `run.sh` checks every
  `.expected` file in a temporary copy, so examples may write files.
- Lessons 022, 023 and 025 have their own `run.sh` (virtual environment, uv
  project, local API server). 025 downloads `httpx` the first time it runs.
- SQL lessons follow the L2 layout: `setup.sql`, `expected/<name>.txt`,
  `misconception_*.sql` for wrong results.
- Java lessons: one folder per example (`demo/`, `weDo/`, `youDo1/`, `broken*/`,
  `wrong*/`) with `expected.txt`, and optional `input.txt` and `needs.txt` (extra
  source files). 019 keeps its old layout because the videos use its files.
- DSA lessons add `test_*.py`: random inputs with a fixed seed, compared with a
  brute-force version or the standard library.
- Expected output is written by hand first, then compared with a real run.
- A lesson is about 280–340 lines, longer than L0, because the examples are
  longer. It still has at most about four new ideas.

## Needed before the remaining tracks

| Tracks | Needs |
|---|---|
| `git/core`, `queue/core`, `nodejs/core` | nothing to install; `git/core` and `queue/core` still have no L0 |
| `java/spring`, `java/spring-boot` | Maven or Gradle dependencies |
| `python/fastapi`, `python/django`, `nodejs/express` | PyPI and npm packages |
| `react/core`, `react-native/core`, `react-native/expo` | npm packages; an emulator or a phone for React Native |
| `database/mysql`, `database/redis`, `queue/rabbitmq`, `queue/kafka` | Docker images (all pulled on 2026-12-22) |
| `llm/core` | an API key and paid calls, or recorded responses; a model download for `ollama-local` |

## Notes

- Every lesson was written and checked by the same agent; nobody else has
  reviewed them yet.
- L2 is written by another agent on `feat/l2-core-lessons`, from the L1 goals in
  the roadmap. Wave 4 can use those lessons as prerequisites. When both branches
  are done, check the cross-references between L1 and L2.
