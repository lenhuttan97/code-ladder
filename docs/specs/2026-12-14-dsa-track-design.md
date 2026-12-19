# Spec (light): DSA track based on LeetCode

Date: 2026-12-14 · Level: light · Status: done (2026-12-20, PR #1)

## Goal

Add a track `dsa` (data structures and algorithms). Lessons are built from
LeetCode problems and teach how to solve them. Purpose: practise algorithmic
thinking (interview level) and turn it into YouTube and TikTok videos, like
the other tracks.

## Approaches

- **One lesson per pattern** (picked): a lesson covers one pattern (for
  example Two Pointers) through 3–4 LeetCode problems, easy to hard. Groups
  knowledge, fits a 5–15 min YouTube video; a single problem can still become
  a vertical clip.
- One lesson per problem: fast to write, but hundreds of folders and short,
  repetitive videos.

## Design

- Track id `dsa/core` (group `dsa`, track `core`); roadmap `roadmap/dsa/core.md`; lessons in
  `tracks/dsa/core/L<n>-<level>/<nnn>-<pattern-slug>/`.
- Roadmap order follows NeetCode 150 / Blind 75 pattern groups (verify the
  current lists before writing the roadmap; cite URLs).
- Theory comes before LeetCode (changed 2026-12-14 at Q's request). 60 lessons
  in three parts plus a final review:
  - Part A, L0 (000–007): theory without code — Big-O, array vs linked list,
    stack and queue, hash table, recursion, trees, graphs, searching and
    sorting ideas. Main source: *Grokking Algorithms* 1st ed., CLRS 3rd ed.
  - Part B, start of L1 (008–017): theory with code — implement each basic
    structure and algorithm from scratch in Python, then compare
    with the standard library.
  - Part C, end of L1 to L4 (018–058): LeetCode patterns, 150 problems
    (NeetCode 150). Easy in L1, Medium in L2, Hard/graph/2-D DP in L3,
    trade-offs and proofs in L4. Each pattern lists its theory lesson as a
    prerequisite.
  - 059: final review of the whole track (structures, algorithms, patterns).
- `lesson.md` per pattern: how to recognise the pattern, then for each
  problem: link to the LeetCode page, a short Vietnamese summary of the
  problem, solution from brute force to optimal, time/space complexity,
  common mistakes.
- Python is the main language for theory and code (changed 2026-12-19 at Q's
  request). Where Java or Node.js differs (library, API behaviour, a trap),
  `lesson.md` adds a section "Khác ở Java và Node.js": prose plus short
  snippets of only the differing lines. No runnable Java or JavaScript files.
- `code/`: Python solutions with `assert` self-checks, run by `code/run.sh`
  (no pytest, so no new dependency).
- `AGENTS.md` track list and `templates/lesson.md` `track:` comment include `dsa`.

## Constraints

- LeetCode problem statements are copyrighted: never copy the statement text
  into lessons, code or videos. Link to the problem and paraphrase in
  Vietnamese; write our own test cases.
- A lesson becomes `verified` only when every solution runs and its tests pass.

## Acceptance criteria

1. `roadmap/dsa/core.md` exists with 60 lessons (000–059), same shape as other roadmaps (sources, L0–L4
   tables with #, lesson, goal, prereqs, sources), every LeetCode problem linked.
2. `tracks/dsa/core/` exists; `AGENTS.md` and `templates/lesson.md` list `dsa/core`.
3. One sample lesson (first LeetCode pattern, 018) with `lesson.md`, `quiz.md`,
   Python solutions whose tests pass, and a "Khác ở Java và Node.js" section.

## Out of scope

- Writing all lessons; video scripts and renders for the sample lesson.
- Installing new tools (JUnit, Maven, pytest) without Q's approval.
