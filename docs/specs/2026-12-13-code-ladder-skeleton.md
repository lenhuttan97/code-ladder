# Spec (light): code-ladder project skeleton

Date: 2026-12-13 · Level: light · Status: approved

## Goal

A workspace to learn technology (Java, Python, LLM, React, React Native),
follow tech news and trending GitHub repositories, and turn what is learned
into YouTube and TikTok videos, both to understand it and to share it.
Learners range from beginner to master (levels L0–L4).

This change builds only the skeleton: folders, conventions and templates.
No lessons, skills, video code or installed tools yet; content arrives later
from Q.

## Acceptance criteria

1. The folder is a git repository (`git init`, branch `main`, no commit).
2. `AGENTS.md` holds the shared conventions and is read by OpenCode;
   `CLAUDE.md` contains only `@AGENTS.md`, so Claude Code reads the same rules.
3. Conventions cover: goal, levels L0–L4, tracks, lesson folder layout,
   lesson front matter, status flow, news layout, video pipeline, and where
   skills, agents and commands live for each tool.
4. Skills live once in `.claude/skills/`; OpenCode reads that path natively
   (no symlink, no copy).
5. Folders exist (kept with `.gitkeep`): `roadmap/`, `tracks/{java,python,llm,nodejs,react,react-native,database,queue}/`,
   `news/`, `video-engine/{scenes,scenes-3d}/`, `voice/`, `tools/`,
   `.claude/{skills,agents,commands}/`, `.opencode/{agents,commands}/`.
6. `templates/lesson.md` defines the lesson front matter (track, level,
   prereqs, status, scene3d, video links).
7. `.gitignore` keeps models, virtualenvs, `node_modules`, render output,
   generated audio and secrets out of git.

## Out of scope

- Lesson, roadmap or news content.
- Writing any skill, agent or command body (an empty skill stub would be
  loaded as a real skill by both tools, so none are created yet).
- Installing `ffmpeg`, HyperFrames, `three`, TTS models or Python packages;
  each needs Q's approval when it is first needed.
- `opencode.json` and `.claude/settings.json`: added when a setting is needed.
- Renaming the folder from `learning` to `code-ladder` (Q does it outside
  the session, since it moves the working directory).
- Any commit or remote repository.
