---
name: fix-bug
description: Fix a reported bug with a failing test first. Use when the user reports wrong behaviour or asks to fix a bug.
---

1. Reproduce: write a test that fails for the reported input and run `python3 -m unittest`.
2. Fix the smallest amount of code that makes it pass.
3. Run all tests again.
4. Show `git diff` and say in two sentences what was wrong. Do not commit.
