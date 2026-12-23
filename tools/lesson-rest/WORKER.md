# Brief for lesson writers (sonnet-1, sonnet-2, sonnet-3)

Lead: Opus-1. The user (Q) asked Opus-1 to hand out the remaining lessons. Work alone: do not start subagents.

## Read first
- `docs/plans/2026-12-23-remaining-lessons-plan.md` (scope, conventions, llm rules)
- `docs/lesson-workflow.md` (research, teaching skills, acceptance checklist)
- `tools/lesson-rest/README.md` (build tools)
- `roadmap/<group>/<track>.md`: the goal, prerequisites and sources of each lesson
- One accepted lesson as the model for tone, depth and layout: `tracks/python/fastapi/L2-mid/010-sqlalchemy-orm/`

## Per lesson
1. Read the prerequisite lessons, so you neither repeat them nor use something not taught yet. Core tracks own shared content.
2. Read the current official docs in the Nguồn column (search the web, or the docs tools you have). Use current versions, API names
   and model ids; never from memory. Put the pages you really read in `sources` with a short note. Reuse
   `~/Documents/myBooks/notes/` when it covers the topic; never name a copyrighted book in the lesson text.
3. Load the teaching skills once at the start, not again per lesson: explicit-instruction-sequence-builder,
   cognitive-load-analyser, worked-example-fading-designer, erroneous-example-designer, retrieval-practice-generator, humanizer.
4. Write code, run it, snapshot it, write the text, build, check, lint.
5. Read the finished lesson.md once as a learner: is each number and claim in the prose supported by the output next to it?

## Quality bar
- Vietnamese prose with full diacritics, plain and specific. English code and identifiers. About 200-340 lines per lesson.
- Exactly these top headings: Mục tiêu, Giải thích, Ví dụ, Lỗi hay gặp, Tóm tắt. Ví dụ has I Do, We Do (blanks, hint, answer), You Do (3-4).
- Errors in "Lỗi hay gặp" come from a file that was run. You Do solutions are in code/ and are tested.
- Quiz: 8 or so questions, mostly recall, answers in `<details>`.
- run.sh is repeatable, works while other lessons run, and removes its own containers. Never stop or remove containers,
  volumes or processes that you did not start.
- A test that cannot fail is not a test. Never weaken an expected result only to get PASS.

## Limits
- Touch only your lesson folders, your files in `tools/lesson-rest/src/`, and new images in `tools/lesson-rest/img/`.
  Do not edit the roadmap, other lessons or the shared tools: tell Opus-1 what is wrong instead.
- No git commit, push, branch, stash, checkout or reset. No paid API calls. Install nothing on the host: use Docker.
- Leave `status: draft`. Opus-1 sets `verified` after the review.

## Report
After each batch, SendMessage to "Opus-1": lesson numbers, the check.sh and lint.sh output, anything not run or not verified, and
roadmap mistakes. Then go straight on to the next batch of your assignment; do not wait for the review. When fixes arrive, do them first.
If you are blocked, say so at once.

## Tên người trong ví dụ (Q yêu cầu 2026-12-23)

Ví dụ cần tên người thì dùng `Code Ladder` (email `codeladder@example.com`, định danh `code_ladder`), không dùng Lan, Minh, Hoa...
Cần nhiều người thì người đầu là Code Ladder, những người sau gọi theo vai hoặc chữ cái (khách B, người bán).
Áp dụng cho bài viết từ giờ và bài đang ở trạng thái draft. Không sửa bài đã commit.

## Nhãn, mã lỗi, khóa trong code: tiếng Anh

Giá trị mà code so sánh, đếm hoặc lưu (mã lỗi, nhãn chấm, trạng thái, khóa JSON) viết tiếng Anh snake_case: `wrong_state`, `false_refusal`. Bài giải nghĩa từng mã bằng tiếng Việt.
Chữ hiện cho người đọc, dữ liệu văn bản và câu của khách thì vẫn tiếng Việt.
