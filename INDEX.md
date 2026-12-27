# Mục lục dùng lại

Đọc file này trước khi viết script, tải ảnh hoặc âm thanh, vẽ cảnh hay dựng
video. Quy tắc nằm ở `AGENTS.md`, mục "Reuse and index".

## Tool chính

| Việc | Tool | Chi tiết |
|---|---|---|
| Viết, dựng, kiểm bài học | `tools/lesson-rest/` (`mk.py`, `snap.sh`, `check.sh`, `lint.sh`, `accept.sh`) | `tools/lesson-rest/README.md` |
| Khung code, Docker image cho bài học | `tools/lesson-rest/templates/`, `tools/lesson-rest/img/` | `tools/lesson-rest/README.md` |
| Tạo, dựng, kiểm video | `video-engine/tools/video_tools/` (`scaffold`, `fill_storyboard`, `check_storyboard`, `build_project`, `retime`, `xfade`, `frame_check`, `loudness`, `srt`, `library`, `retake`, `approve`, `check_voice`: câu đọc lệch lời, `answer_pairs`: phiếu cặp hỏi–đáp, `preview_scenes`: dựng thử vài cảnh, `clean_done`: xoá file dư của bài đã duyệt) | `AGENTS.md`, "Installed tools" |
| Dựng và render một video bằng hai lệnh; hướng dẫn cho worker và người kiểm | `video-engine/tools/video.sh` (`build`, `render`), `video-engine/tools/lead.sh` (lead: `see`, `snap`, `approve`), `WORKER.md`, `REVIEWER.md` | `video-engine/tools/WORKER.md` |
| Web công khai bài giảng; lấy link một bài để dán vào mô tả video | `web/` (`npm run dev`, `npm run build`, `npm run link -- <group>/<track>/<nnn>`, `npm run scenes` để lấy sơ đồ từ video) | `web/README.md` |
| Giọng đọc | `video-engine/voice/tts.py` | `video-engine/voice/README.md` |
| Cắt, ghép footage | `.claude/skills/ffmpeg-skill/` | `AGENTS.md`, "Footage tools" |
| Vẽ mascot | `video-engine/brand/build_mascot.py` | `video-engine/brand/README.md` |

Bộ cũ `tools/lesson-l2/`, `tools/lesson-l3/`, `tools/lesson-l4/` giữ để tham khảo và sửa bài
đã viết bằng chúng. Cần tính năng nào của bộ cũ thì đưa vào `tools/lesson-rest/`.

## Ảnh, âm thanh, cảnh

| Loại | Mục lục | Ghi chú |
|---|---|---|
| SFX, nhạc nền, icon, minh họa, ảnh, clip | `video-engine/library/index.json` | có nguồn và giấy phép; file media chỉ nằm trên máy |
| Mascot, avatar, font, âm intro và outro | `video-engine/brand/README.md` | nhân vật trên hình luôn là mascot |
| Cảnh video dùng lại | `video-engine/schema/scene-catalog.json` | code ở `video-engine/scenes/` |
| Clip công thức, clip 3D | `video-engine/clips/README.md` | ManimCE, Three.js |

## Video đã render

Đường dẫn tính từ `video-engine/out/` (không vào git).

| Bài | Định dạng | File | Trạng thái |
|---|---|---|---|
| llm/core 001 | ngắn | `llm/L0-beginner/llm-core-001-what-is-generative-ai-tiktok.mp4` | chờ Q duyệt |
| llm/core 001 | dài | `llm/L0-beginner/llm-core-001-what-is-generative-ai-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 002 | ngắn | `llm/L0-beginner/llm-core-002-how-llm-works-tiktok.mp4` | chờ Q duyệt |
| llm/core 002 | dài | `llm/L0-beginner/llm-core-002-how-llm-works-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 003 | ngắn | `llm/L0-beginner/llm-core-003-llm-limits-tiktok.mp4` | chờ Q duyệt |
| llm/core 003 | dài | `llm/L0-beginner/llm-core-003-llm-limits-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 004 | ngắn | `llm/L0-beginner/llm-core-004-choosing-ai-tools-tiktok.mp4` | chờ Q duyệt |
| llm/core 004 | dài | `llm/L0-beginner/llm-core-004-choosing-ai-tools-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 005 | ngắn | `llm/L0-beginner/llm-core-005-ai-fluency-4d-tiktok.mp4` | chờ Q duyệt |
| llm/core 005 | dài | `llm/L0-beginner/llm-core-005-ai-fluency-4d-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 006 | ngắn | `llm/L0-beginner/llm-core-006-dividing-work-with-ai-tiktok.mp4` | chờ Q duyệt |
| llm/core 006 | dài | `llm/L0-beginner/llm-core-006-dividing-work-with-ai-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 007 | ngắn | `llm/L0-beginner/llm-core-007-writing-prompts-tiktok.mp4` | chờ Q duyệt |
| llm/core 007 | dài | `llm/L0-beginner/llm-core-007-writing-prompts-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 008 | ngắn | `llm/L0-beginner/llm-core-008-checking-ai-answers-tiktok.mp4` | chờ Q duyệt |
| llm/core 008 | dài | `llm/L0-beginner/llm-core-008-checking-ai-answers-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 009 | ngắn | `llm/L0-beginner/llm-core-009-responsible-ai-use-tiktok.mp4` | chờ Q duyệt |
| llm/core 009 | dài | `llm/L0-beginner/llm-core-009-responsible-ai-use-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 010 | ngắn | `llm/L0-beginner/llm-core-010-what-is-ai-agent-tiktok.mp4` | chờ Q duyệt |
| llm/core 010 | dài | `llm/L0-beginner/llm-core-010-what-is-ai-agent-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 011 | ngắn | `llm/L0-beginner/llm-core-011-what-is-mcp-tiktok.mp4` | chờ Q duyệt |
| llm/core 011 | dài | `llm/L0-beginner/llm-core-011-what-is-mcp-youtube.mp4` | chờ Q duyệt, có `.srt` |
| llm/core 012 | ngắn | `llm/L0-beginner/llm-core-012-project-ai-study-buddy-tiktok.mp4` | chờ Q duyệt |
| llm/core 012 | dài | `llm/L0-beginner/llm-core-012-project-ai-study-buddy-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 000 | ngắn | `python/L0-beginner/python-core-000-what-is-python-tiktok.mp4` | chờ Q duyệt |
| java/core 019 | ngắn | `demo/java-core-019-hashmap-tiktok.mp4` | mẫu |
| java/core 019 | dài | `demo/java-core-019-hashmap-youtube-sample.mp4` | mẫu, có `.srt` |
| python/core 001 | ngắn | `python/L0-beginner/python-core-001-install-and-run-tiktok.mp4` | chờ Q duyệt |
| python/core 002 | ngắn | `python/L0-beginner/python-core-002-hello-world-tiktok.mp4` | chờ Q duyệt |
| python/core 003 | ngắn | `python/L0-beginner/python-core-003-data-types-tiktok.mp4` | chờ Q duyệt |
| python/core 001 | dài | `python/L0-beginner/python-core-001-install-and-run-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 000 | dài | `python/L0-beginner/python-core-000-what-is-python-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 002 | dài | `python/L0-beginner/python-core-002-hello-world-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 004 | ngắn | `python/L0-beginner/python-core-004-operators-tiktok.mp4` | chờ Q duyệt |
| python/core 005 | ngắn | `python/L0-beginner/python-core-005-strings-tiktok.mp4` | chờ Q duyệt |
| python/core 003 | dài | `python/L0-beginner/python-core-003-data-types-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 006 | ngắn | `python/L0-beginner/python-core-006-input-and-cast-tiktok.mp4` | chờ Q duyệt |
| python/core 007 | ngắn | `python/L0-beginner/python-core-007-conditionals-tiktok.mp4` | chờ Q duyệt |
| python/core 005 | dài | `python/L0-beginner/python-core-005-strings-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 004 | dài | `python/L0-beginner/python-core-004-operators-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 006 | dài | `python/L0-beginner/python-core-006-input-and-cast-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 008 | ngắn | `python/L0-beginner/python-core-008-match-case-tiktok.mp4` | chờ Q duyệt |
| python/core 008 | dài | `python/L0-beginner/python-core-008-match-case-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 007 | dài | `python/L0-beginner/python-core-007-conditionals-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 009 | dài | `python/L0-beginner/python-core-009-loops-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 009 | ngắn | `python/L0-beginner/python-core-009-loops-tiktok.mp4` | chờ Q duyệt |
| python/core 010 | ngắn | `python/L0-beginner/python-core-010-lists-tiktok.mp4` | chờ Q duyệt |
| python/core 011 | ngắn | `python/L0-beginner/python-core-011-project-number-guess-tiktok.mp4` | chờ Q duyệt |
| python/core 010 | dài | `python/L0-beginner/python-core-010-lists-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 011 | dài | `python/L0-beginner/python-core-011-project-number-guess-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 021 | ngắn | `python/L1-junior/python-core-021-datetime-zoneinfo-tiktok.mp4` | chờ Q duyệt |
| python/core 012 | ngắn | `python/L1-junior/python-core-012-functions-tiktok.mp4` | chờ Q duyệt |
| python/core 021 | dài | `python/L1-junior/python-core-021-datetime-zoneinfo-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 022 | ngắn | `python/L1-junior/python-core-022-virtualenv-and-pip-tiktok.mp4` | chờ Q duyệt |
| python/core 023 | ngắn | `python/L1-junior/python-core-023-uv-basics-tiktok.mp4` | chờ Q duyệt |
| python/core 013 | ngắn | `python/L1-junior/python-core-013-tuples-dicts-sets-tiktok.mp4` | chờ Q duyệt |
| python/core 024 | ngắn | `python/L1-junior/python-core-024-project-expense-report-tiktok.mp4` | chờ Q duyệt |
| python/core 023 | dài | `python/L1-junior/python-core-023-uv-basics-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 012 | dài | `python/L1-junior/python-core-012-functions-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 022 | dài | `python/L1-junior/python-core-022-virtualenv-and-pip-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 024 | dài | `python/L1-junior/python-core-024-project-expense-report-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 025 | ngắn | `python/L1-junior/python-core-025-http-requests-tiktok.mp4` | chờ Q duyệt |
| python/core 014 | ngắn | `python/L1-junior/python-core-014-scope-and-lambda-tiktok.mp4` | chờ Q duyệt |
| python/core 013 | dài | `python/L1-junior/python-core-013-tuples-dicts-sets-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 025 | dài | `python/L1-junior/python-core-025-http-requests-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 014 | dài | `python/L1-junior/python-core-014-scope-and-lambda-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 026 | ngắn | `python/L1-junior/python-core-026-debugging-tiktok.mp4` | chờ Q duyệt |
| python/core 015 | ngắn | `python/L1-junior/python-core-015-sorting-with-key-tiktok.mp4` | chờ Q duyệt |
| python/core 027 | ngắn | `python/L1-junior/python-core-027-classes-tiktok.mp4` | chờ Q duyệt |
| python/core 026 | dài | `python/L1-junior/python-core-026-debugging-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 027 | dài | `python/L1-junior/python-core-027-classes-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 028 | ngắn | `python/L1-junior/python-core-028-inheritance-tiktok.mp4` | chờ Q duyệt |
| python/core 016 | ngắn | `python/L1-junior/python-core-016-exceptions-tiktok.mp4` | chờ Q duyệt |
| python/core 029 | ngắn | `python/L1-junior/python-core-029-project-bank-accounts-tiktok.mp4` | chờ Q duyệt |
| python/core 015 | dài | `python/L1-junior/python-core-015-sorting-with-key-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 028 | dài | `python/L1-junior/python-core-028-inheritance-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 020 | ngắn | `python/L1-junior/python-core-020-csv-and-json-tiktok.mp4` | chờ Q duyệt |
| python/core 016 | dài | `python/L1-junior/python-core-016-exceptions-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 029 | dài | `python/L1-junior/python-core-029-project-bank-accounts-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 017 | ngắn | `python/L1-junior/python-core-017-modules-and-stdlib-tiktok.mp4` | chờ Q duyệt |
| python/core 019 | ngắn | `python/L1-junior/python-core-019-file-io-tiktok.mp4` | chờ Q duyệt |
| python/core 018 | ngắn | `python/L1-junior/python-core-018-project-contact-book-tiktok.mp4` | chờ Q duyệt |
| python/core 017 | dài | `python/L1-junior/python-core-017-modules-and-stdlib-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 020 | dài | `python/L1-junior/python-core-020-csv-and-json-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 019 | dài | `python/L1-junior/python-core-019-file-io-youtube.mp4` | chờ Q duyệt, có `.srt` |
| python/core 018 | dài | `python/L1-junior/python-core-018-project-contact-book-youtube.mp4` | chờ Q duyệt, có `.srt` |
| mọi cảnh | 9:16 | `demo/gallery.mp4` | mẫu |
