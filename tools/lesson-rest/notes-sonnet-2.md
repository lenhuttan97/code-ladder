# sonnet-2 queue and state (read after compaction, with WORKER.md)

I am sonnet-2; lead is Opus-1 (SendMessage, report per batch of 3-5 lessons; do not wait for review; apply fixes first).
No commits, no subagents, status: draft (keep "verified" where set), only my lesson folders, src/, img/, this note.
Rules from the lead: English identifiers, enum values and file names (data text stays Vietnamese); never `response.content[0].text`;
run.sh starts/stops only its own containers, no fixed names or ports; do not repeat database/core, queue/core, react/core.

## Queue (finish one tier before the next)
1. llm/core: 025-027, then 028-030, 031-033 (report 024-027 together: check.sh + lint.sh)
2. L1: database/redis 001-005, queue/rabbitmq 001-005, queue/kafka 001-005, react-native/core 001-007, react-native/expo 001-003
3. L2: queue/core 013-020, redis 006-013, rabbitmq 006-012, kafka 006-013, react-native/core 008-014, expo 004-008
4. L3: redis 014-021, rabbitmq 013-015, kafka 014-017, react-native/core 015-021, expo 009-013
5. L4: queue/core 025-027, redis 022-025, rabbitmq 016-018, kafka 018-021, react-native/core 022-024

## Progress
- 022, 023, 024: accepted and committed by Opus-1 (023: they renamed `short` to `other` in broken_dimensions.py).
- 024 data files renamed to docs/returns.md, shipping.md, warranty.md (done, rebuilt, PASS; uncommitted).
- 025: done, PASS, renamed too; Opus-1 read the content: OK.
- 026, 027, 028, 029, 030: done and reported. 031 committed. 032: code done, recording grader_run.json, lesson text missing. 033: code in progress. Report to Opus-1 after 032-033, then L1 redis, rabbitmq, kafka.
- Examples that need a person name use "Code Ladder" (codeladder@example.com, code_ladder).
- When explaining why a method wins, print the overlapping terms from code; do not guess.

## Facts
- Docker images: ladder-llmapi (anthropic SDK, mcp 2.4.1, psycopg), ladder-pycore, ladder-embed (mine, to record vectors), pgvector/pgvector:1.0.0-pg18.
- Templates in templates/: fake_claude.py, run_llmapi.sh, run_pytest.sh (needs broken_* handling).
- Local models in Ollama: llama3.1:8b, nomic-embed-text. Model id used in code: claude-opus-5-6.
- STOP order from Opus-1 (Q): finish 032 and 033 (check + lint), report, then stop. Do not open redis/rabbitmq/kafka; keep that queue for next time.
- 032, 033: DONE (check + lint PASS), reported. Stopped.
