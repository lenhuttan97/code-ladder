---
name: video-script
description: Use when starting a new code-ladder video (short 9:16 or long 16:9) from a lesson, when writing or fixing a voice script `voice-<fmt>.txt`, or when a production has no `PLAN-<fmt>.md` yet.
---

# video-script — lesson → approved voice script (Steps 1–4)

Process owner: `docs/specs/2026-12-19-video-skills.md` ("Quy trình"). This skill
covers Steps 1–4; then `video-storyboard` (5–11) and `video-build` (12–22).
Every video is a full SDD run: this skill is the **Specify** phase and ends at
the ⛔ Q checkpoint of Step 4.

## Start: create the plan

1. Production folder: `video-engine/productions/<group>/<track>/<nnn>-<slug>/`.
2. Copy `video-engine/templates/video-plan.md` to `PLAN-<fmt>.md` there
   (`fmt` = `tiktok` for the short video, `youtube` for the long one; two
   formats = two plans). Fill the header.
3. If `PLAN-<fmt>.md` already exists: read it and continue from the first
   `doing` / `todo` step. Do not restart.
4. If the production already has files but no plan (an older video): create
   the plan, set a step `done` only where the lead re-checks its evidence now,
   and ask Q before overwriting any existing script, voice or project file.

Plan rules: only the lead sets `done`, with evidence in the row. A failure sets
`failed`, adds one try and quotes the error; on try 3 the step goes to a Sonnet
subagent. At ⛔ set `waiting-Q`.

## Steps

| Step | Do | Done when (go on) | Not met |
|---|---|---|---|
| 1 | Read `lesson.md`. Pick format (short / long) and kind: `beginner` for L0, `tech` for L1+ (`docs/video-style.md` "Hai loại video"). Write ONE sentence: "this video solves …". A short video solves exactly one problem. | lesson front matter is `status: verified`; the sentence is in the plan Notes | lesson not verified: stop, tell Q |
| 2 | Split into the required segments of the format: `docs/video-style.md` "Cấu trúc một video ngắn" / "Cấu trúc một video dài" and "Phần bắt buộc trong video tech/beginner". Short video: hook (0–3 s) → context → 2–3 main ideas in pictures (diagram / analogy / compare / stat) → twist (`mistake` + `react`) → answer + CTA; at most 1–2 `code` scenes of ≤ 8 lines, no `terminal`. Long video: the full structure of "Cấu trúc một video dài". | every required segment is present; one idea per segment | fix the list |
| 3 | Write `<production>/assets/voice-<fmt>.txt`: **one line per scene**, in scene order, spoken Vietnamese, short sentences. | read aloud (≈ 150 words/min): short 60–120 s (up to 180 s is fine, 5 min max), long 10–15 min, at least 8, longer when the content needs it, never padded (`docs/video-style.md` "Độ dài"); rules below all hold | rewrite the long lines |
| 4 ⛔ | Send Q the script, the scene list and the estimated length. | Q approves (log it in "Q decisions") | go back to Step 2 or 3 as Q says |

## Script rules (check each before Step 4)

- Hook in the first line: a question or a number the viewer feels (`get() trả về null?!`).
- Analogy phrases: "Ví dụ…", "Giống như là…"; never "ví von".
- Short video CTA: the full version is "ở mô tả và bình luận". **Never mention
  YouTube in a short video** (`grep -c YouTube voice-tiktok.txt` must be 0).
- Code names exactly as in `code/` of the lesson; read symbols as words a
  listener understands ("Point một hai", `__eq__` = "dunder eq"). List the
  readings you chose in the Step 4 message so Q approves them.
- Numbers and claims come from the lesson; nothing invented.
- Before Step 4, run the `humanizer` skill's ideas over `voice-<fmt>.txt` (it is written for English; for Vietnamese remove empty openers, forced triples, inflated claims and filler). Keep one line per scene, the hook, the CTA and every code reading unchanged in meaning.

## Common mistakes

| Mistake | Fix |
|---|---|
| Starting storyboard before Q approved the script | Step 4 is a stop: wait |
| Two problems in one short video | keep one, move the other to the long video |
| CTA "trên YouTube" in a short video | "ở mô tả và bình luận" |
| Script lines that do not map to scenes | one line = one scene |

Next: `video-storyboard`.
