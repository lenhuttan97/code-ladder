# sonnet-1: queue and state (re-read WORKER.md and this file after a compact)

Lead: Opus-1 (SendMessage). Report per batch of 3-5 lessons; fix review findings before new lessons.
Rules: roadmap/<group>/<track>.md is the brief; official docs of pinned versions; identifiers, labels and file names in English; status draft; no commit; only own lesson folders; do not repeat core-track content. Length over 340 lines is fine. Never run snap.sh without the lesson code dir as first argument.

## Queue, in order
- llm/core: 019 (done, rename fake model sent), 020, 021 (one batch), 034-036, 037-039, 043
- wave 2 L1 (no need to wait): python/fastapi 001-007, then python/django 001-007 (image ladder-pyweb; read prereqs of existing L2 lessons so slugs/content match)
- L2: database/postgresql 006-014, database/mysql 006-012, react/core 015-021, react/nextjs 001-006
- L3: fastapi 018-028, django 019-029, postgresql 015-023, mysql 013-020, react/core 022-028, nextjs 007-012
- L4: fastapi 029-034, django 030-035, postgresql 024-029, mysql 021-025, react/core 029-032, nextjs 013-015

## Accepted
llm 013-018 accepted and committed. 019-021 committed; 034-036 reported. Next: 037-039, 043. New rule: example person name is "Code Ladder" (codeladder@example.com, code_ladder), see end of WORKER.md.

## llm shared pieces
image ladder-llmapi; templates/fake_claude.py, run_llmapi.sh. SDK 2.x: no temperature/top_p/top_k.
036 codes renamed to English (done); report it with 037-039. Keys/labels/error codes English, user-facing text Vietnamese. 037 attack_log.json recorded (10/10 plain, 9/10 guarded), writing lesson.
037, 038 written PASS. Next 039 (report batch 036-039), then 043.
039 written PASS, batch 036-039 reported. Next 043, then fastapi L1.
043 done & reported. LLM queue finished. Now wave 2: python/fastapi 001-007, then django 001-007; batches of 3-5.
STOPPED 2026-12-23 on Q's request (via Opus-1): no new lessons. Wave 2 not started (no lesson files). Prep done: image ladder-fastapi (img/fastapi.Dockerfile, fastapi[standard] 0.168.4; 'fastapi dev --no-reload' verified in it).
