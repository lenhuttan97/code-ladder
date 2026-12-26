# Web công khai bài giảng, đợt 1: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** web tĩnh trong `web/` hiện bài, quiz, code ví dụ theo track và roadmap, deploy được trên Vercel.

**Architecture:** tầng nội dung (TypeScript thuần, chạy lúc build) đọc `../roadmap` và `../tracks` thành một `Catalog`; Next.js xuất tĩnh dựng trang từ `Catalog`. Phần chạy trên trình duyệt chỉ gồm: đổi giao diện, dialog miễn trừ, nút chép, quiz, trình phát video, Mermaid.

**Tech Stack:** Next.js 16 (App Router, `output: "export"`), React 19, TypeScript 5.9, gray-matter, unified + remark, shiki, mermaid, vitest.

**Spec:** `docs/specs/2026-12-26-web-publish-design.md` (đọc cùng plan; màu, chữ, bố cục, bảng dialog lấy ở đó).

## Tiến độ

| Task | Nội dung | Trạng thái |
|---|---|---|
| 1 | Khung dự án và đọc roadmap | xong |
| 2 | Đọc bài, quiz, code, link video | xong |
| 3 | Ghép Catalog | xong |
| 4 | Token, khung trang, giao diện, Giới thiệu, 404 | xong |
| 5 | Trang chủ và trang track (cái thang) | xong |
| 6 | Trang bài: nội dung markdown | xong (chưa kiểm trên trình duyệt) |
| 7 | Trang bài: code, quiz, video, điều hướng | xong (chưa kiểm trên trình duyệt) |
| 8 | Dialog miễn trừ | xong (chưa kiểm trên trình duyệt) |
| 9 | Link đã công bố, kiểm bản xuất, Vercel, tài liệu | xong (chưa kiểm trên trình duyệt) |

## Thay đổi sau Task 5: kiểu Vercel Docs

`Ladder` đã bỏ. Task 6 và 7 dựng trang bài bằng `DocsShell({ tracks, current, currentUrl, toc, children })`:
sidebar (`Sidebar`), nội dung, cột "Trên trang này" (`Toc`, nhận `headings` của `MarkdownRenderer`).
Không tạo `TrackSidebar`. Màu và bố cục theo spec hiện tại.

## Kiến trúc

```
web/
  package.json  next.config.ts  tsconfig.json  vercel.json  published-links.json
  scripts/links.mjs                 lấy và kiểm link đã công bố
  src/content/types.ts              kiểu dữ liệu
  src/content/services/             interface
  src/content/services/impl/        RoadmapParser, LessonReader, CatalogBuilder, MarkdownRenderer
  src/content/compose.ts            nơi duy nhất nối implementation; export getCatalog()
  src/lib/                          disclaimer.ts, video.ts, levels.ts (hàm thuần)
  src/messages/vi.ts                mọi chữ của giao diện
  src/app/                          layout, page, gioi-thieu, not-found,
                                    [group]/[track]/page, [group]/[track]/[lesson]/page
  src/components/                   mỗi file một thành phần
  src/styles/                       tokens.css, globals.css
  public/                           mascot, favicon
  src/fonts/                        font chép từ video-engine/brand/fonts, kèm OFL
  test/                             test và test/fixtures/repo/{roadmap,tracks}
```

Kiểu dữ liệu (`src/content/types.ts`), dùng chung cho mọi task:

```ts
type Level = "L0" | "L1" | "L2" | "L3" | "L4";
interface RoadmapRow { number: string; slug: string; title: string; goal: string; level: Level }
interface RoadmapLevel { level: Level; name: string; goal: string; rows: RoadmapRow[] }
interface Roadmap { group: string; track: string; levels: RoadmapLevel[] }
interface CodeFile { path: string; language: string; content: string; isSolution: boolean }
interface QuizItem { question: string; answer: string }            // markdown
interface LessonSource {
  group: string; track: string; level: Level; number: string; slug: string;
  title: string; status: string; prereqs: string[];
  body: string; quizIntro: string; quiz: QuizItem[]; files: CodeFile[];
  youtubeId: string | null; tiktokUrl: string | null;
}
interface LessonRef { url: string; number: string; title: string; level: Level }
interface Prereq { label: string; url: string | null }             // label dạng "java/core#017"
interface Lesson extends LessonSource { url: string; goal: string; prereqLinks: Prereq[]; prev: LessonRef | null; next: LessonRef | null }
interface TrackLevel { level: Level; name: string; goal: string; lessons: Lesson[] }  // lessons rỗng = "chưa có bài"
interface Track { group: string; track: string; url: string; levels: TrackLevel[] }
interface Catalog { tracks: Track[] }
```

`LessonSource` không có `sources` và `license_note`, nên không trang nào hiện được hai trường đó.

## Phụ thuộc cần cài

Duyệt plan là duyệt cài các gói này (đều MIT, trừ TypeScript Apache-2.0); không thêm gói khác nếu chưa hỏi Q.

- runtime: `next`, `react`, `react-dom`, `gray-matter`, `unified`, `remark-parse`, `remark-gfm`, `remark-rehype`, `@shikijs/rehype`, `shiki`, `hast-util-to-jsx-runtime`, `mermaid`
- dev: `typescript@5.9`, `vitest`, `@types/node`, `@types/react`, `@types/react-dom`

## Global Constraints

- `video-engine/` không có trong worktree: chép font và mascot từ checkout chính (`<checkout chính>/video-engine/brand/`), chỉ đọc.
- Mã web chỉ nằm trong `web/`. Không sửa `tracks/`; `roadmap/` chỉ sửa đúng 2 dòng ở Task 1.
- Next.js xuất tĩnh, không API route, không server runtime. Node `22.x`.
- Đọc tài liệu đi kèm bản đã cài (`web/node_modules/next/dist/docs/`) trước khi dùng API của Next; không viết theo trí nhớ.
- Theo quy tắc OOP của Q: class làm việc có interface ở `services/`, nhận cộng sự qua constructor.
- Chữ giao diện chỉ nằm ở `src/messages/vi.ts`. Link tiếng Việt không có tiền tố.
- Màu chỉ khai ở `src/styles/tokens.css`; component không viết mã màu.
- Không link tới repo này, không ghi tên tài khoản GitHub. Không gọi dịch vụ ngoài khi tải trang (font tự chứa; YouTube chỉ sau khi bấm).
- Dùng được từ 360 px, bằng bàn phím; vùng bấm 44 × 44 px; tương phản chữ 4.5:1.
- Lệnh chạy từ `web/`: `npm test`, `npm run typecheck`, `npm run build`.
- Commit sau mỗi task nếu Q cho phép khi bắt đầu; `git add` từng file, kiểu `feat(web): ...`. Không push.
- Xong mỗi task: tích bước, cập nhật bảng Tiến độ.

## Review Focus

1. Bảng markdown trong roadmap có `\|` trong ô hoặc slug có chữ hoa (`useState`): parser vẫn tách đúng cột (test ở Task 1).
2. Code hoặc markdown chứa `<...>` (generic Java, JSX, HTML mẫu): hiện nguyên chữ, không bị nuốt hay chạy (Task 6).
3. `localStorage` hoặc cookie bị chặn (webview trong app TikTok): web vẫn đọc được, dialog vẫn đóng được (Task 4, Task 8).
4. Sơ đồ ASCII rộng trên màn 360 px: cuộn trong khung, không lệch cột, không làm trang cuộn ngang (Task 6).
5. Bài có nhiều file code lồng thư mục và file lớn: chỉ hiện file đúng luật lọc, trang vẫn nhẹ (Task 2, Task 7).

---

### Task 1: Khung dự án và đọc roadmap

**Files:**
- Create: `web/package.json`, `web/tsconfig.json`, `web/next.config.ts`, `web/.gitignore` (`.next/`, `out/`, `node_modules/`, `next-env.d.ts`)
- Create: `web/src/content/types.ts`, `services/roadmapParser.ts`, `services/impl/MarkdownRoadmapParser.ts`
- Test: `web/test/roadmap.test.ts`
- Modify: `roadmap/dsa/core.md:31`, `roadmap/llm/core.md:27` (chuyển ghi chú làm video khỏi dòng "Mục tiêu bậc" xuống dòng riêng)

**Interfaces:**
- Produces: `interface RoadmapParser { parse(group: string, track: string, markdown: string): Roadmap }`; scripts `dev`, `build`, `test` (`vitest run`), `typecheck` (`tsc --noEmit`).

- [x] **Step 1:** `npm init`, cài các gói ở mục "Phụ thuộc", `engines.node: "22.x"`, `next.config.ts` với `output: "export"` và `images.unoptimized: true`.
- [x] **Step 2:** viết test. Đầu vào là chuỗi roadmap ngắn chép đúng định dạng thật.

```ts
it("reads level heading, goal and rows", () => {
  const r = parser.parse("queue", "core", md);
  expect(r.levels[0]).toMatchObject({ level: "L0", name: "Beginner", goal: "giải thích được hàng đợi giải quyết vấn đề gì." });
  expect(r.levels[0].rows[0]).toEqual({ number: "001", slug: "why-queue", title: "Vì sao cần hàng đợi", goal: "Tách việc chậm khỏi request", level: "L0" });
});
it("keeps escaped pipes and capital slugs", ...)      // slug "useState", goal chứa "a | b"
it("drops the source column and everything outside level tables", ...)  // JSON.stringify(r) không chứa "http" hay "Đối chiếu"
it("accepts level headings with a suffix", ...)       // "## L4 — Master (tùy chọn)" → name "Master"
it("parses every roadmap in the repository", ...)     // 24 file, mỗi file ít nhất một level có rows
```

- [x] **Step 3:** `npm test` → FAIL. Viết `MarkdownRoadmapParser`: heading `^## (L[0-4]) — (\w+)`, dòng `^Mục tiêu bậc:`, bảng có tiêu đề `#`, tách ô ở `|` không có `\` đứng trước, ô bài `` `slug` — title `` với slug `[A-Za-z0-9-]+`. Gặp `##` khác thì ra khỏi level.
- [x] **Step 4:** `npm test && npm run typecheck` → PASS. Commit `feat(web): scaffold and roadmap parser`.

### Task 2: Đọc bài, quiz, code, link video

**Files:**
- Create: `web/src/content/services/lessonReader.ts`, `services/impl/FsLessonReader.ts`, `web/src/lib/video.ts`
- Create: `web/test/fixtures/repo/tracks/...` (một bài đủ quiz, code có `expected/`, `demo.expected`, `youDo1.py`, file 60 KB, file nhị phân; một thư mục chỉ có `code/`; một bài `draft`)
- Test: `web/test/lessonReader.test.ts`, `web/test/video.test.ts`

**Interfaces:**
- Consumes: `types.ts`.
- Produces: `interface LessonReader { readAll(): LessonSource[] }`; `new FsLessonReader(repoRoot: string)`; `youtubeId(url: string | null): string | null`; `tiktokUrl(url: string | null): string | null`. Lỗi là `Error` có đường dẫn file trong message.

- [x] **Step 1:** viết test.

```ts
it("takes track, number and slug from the path, not from frontmatter", ...)  // frontmatter "track: java" → track "core"
it("skips drafts and folders without lesson.md", ...)
it("pairs quiz questions with answers by number", ...)  // quizIntro = đoạn trước câu 1; câu hỏi giữ nguyên khối code bên trong
it("throws with the file path when quiz numbers do not match", ...)
it("throws with the file path when title, level, status or prereqs is missing", ...)
it("filters code files", () => {
  expect(paths).toEqual(["demo.py", "run.sh", "youDo1.py"]);   // bỏ expected/, *.expected, nhị phân, > 50 KB, __pycache__, node_modules, .gitkeep
  expect(files.find(f => f.path === "youDo1.py")!.isSolution).toBe(true);  // tên khớp /you_?do/i
});
// video.test.ts
it.each([["https://youtu.be/abc123DEF45"], ["https://www.youtube.com/watch?v=abc123DEF45&t=3"], ["https://youtube.com/shorts/abc123DEF45"]])(…) // "abc123DEF45"
it("returns null for null and throws for another host or a bad id", ...)
```

- [x] **Step 2:** chạy → FAIL. Viết code. Quiz: phần trước `<details>` là câu hỏi, phần sau `<summary>Đáp án gợi ý</summary>` là đáp án; mỗi mục bắt đầu bằng `^N. ` ở cột 0, ngoài khối code.
- [x] **Step 3:** thêm test `reads all lessons in the repository` (đọc repo thật: số bài = số `lesson.md` không `draft`; không throw). Chạy → PASS; lỗi ở bài thật thì báo Q, không sửa bài.
- [x] **Step 4:** commit `feat(web): read lessons, quizzes and code`.

### Task 3: Ghép Catalog

**Files:**
- Create: `services/catalogBuilder.ts`, `services/impl/DefaultCatalogBuilder.ts`, `src/content/compose.ts`, `src/lib/levels.ts`
- Test: `web/test/catalog.test.ts`, `web/test/levels.test.ts`

**Interfaces:**
- Consumes: `RoadmapParser`, `LessonReader`.
- Produces: `interface CatalogBuilder { build(): Catalog }`; `compose.ts` export `getCatalog(): Catalog` (cache trong module, `repoRoot = path.join(process.cwd(), "..")`); `visibleLevels(levels: TrackLevel[]): TrackLevel[]`; `lessonUrl(group, track, number, slug): string` → `/java/core/001-jdk-setup`.

- [x] **Step 1:** viết test với parser và reader giả đưa qua constructor.

```ts
it("orders lessons by roadmap and hides unwritten rows", ...)
it("throws when a lesson folder is not in the roadmap", ...)        // message có đường dẫn bài
it("omits tracks without lessons", ...)
it("keeps an empty level only between two written levels", ...)     // viết L1, L3 → L1, L2 (rỗng), L3; L0 và L4 bị bỏ
it("links prev and next across levels, skipping the gap", ...)
it("links a written prerequisite and leaves a missing one as plain label", () => {
  // "tracks/java/core/L1-junior/018-arraylist" → { label: "java/core#018", url: "/java/core/018-arraylist" | null }
});
it("takes the lesson goal from the roadmap row", ...)
```

- [x] **Step 2:** FAIL → viết → PASS. Thêm test trên repo thật: tổng bài trong catalog = số bài `FsLessonReader` đọc.
- [x] **Step 3:** commit `feat(web): build lesson catalog`.

### Task 4: Token, khung trang, giao diện, Giới thiệu, 404

**Files:**
- Create: `src/styles/tokens.css`, `globals.css`, `src/messages/vi.ts`, `src/app/layout.tsx`, `page.tsx` (tạm), `gioi-thieu/page.tsx`, `not-found.tsx`, `src/components/{SiteHeader,SiteFooter,ThemeSwitch}.tsx`, `src/fonts/*`, `public/mascot/{oops,neutral}.svg`, `public/favicon.svg`
- Test: `web/test/tokens.test.ts`

**Interfaces:**
- Produces: biến CSS `--bg --surface --text --muted --link --line --ok --warn --err`; `vi` (object chữ); `<SiteHeader trail={{label: string, url?: string}[]} />`.

- [x] **Step 1:** test đọc `tokens.css`, tính tương phản mọi cặp `--text/--muted/--link/--ok/--warn/--err` trên `--bg` và `--surface` ở cả hai giao diện, `expect(ratio).toBeGreaterThanOrEqual(4.5)`.
- [x] **Step 2:** viết token đúng bảng màu trong spec. Giao diện: `:root` là light; `@media (prefers-color-scheme: dark)` cho dark khi không có `data-theme`; `[data-theme="dark"|"light"]` ghi đè. Cả bảng cú pháp `#0a1422` không đổi theo giao diện.
- [x] **Step 3:** `layout.tsx`: `lang="vi"`, script inline trong `<head>` đọc `localStorage.theme` (bọc `try`) để không chớp màu, link "Bỏ qua tới nội dung", header, footer một dòng lưu ý + link `/gioi-thieu`. `ThemeSwitch`: ba lựa chọn Sáng, Tối, Theo máy; lưu lỗi thì vẫn đổi trong phiên. Font qua `next/font/local`.
- [x] **Step 4:** trang Giới thiệu chép khối "Miễn trừ trách nhiệm" của `README.md`, đổi "nội dung trong repo này" thành "nội dung trên web này", không nêu điều khoản dùng lại. 404: mascot `oops`, nút "Về trang chủ".
- [x] **Step 5:** `npm test && npm run build` → PASS. Mở bằng `playwright-cli`: đổi ba giao diện, reload giữ lựa chọn, console không lỗi. Commit `feat(web): design tokens and page shell`.

### Task 5: Trang chủ và trang track

**Files:**
- Modify: `src/app/page.tsx`
- Create: `src/app/[group]/[track]/page.tsx`, `src/components/Ladder.tsx`

**Interfaces:**
- Consumes: `getCatalog()`, token, `vi`.
- Produces: route `/<group>/<track>`; `<Ladder levels={TrackLevel[]} currentUrl?: string compact?: boolean />` (Task 7 dùng bản `compact`).

- [x] **Step 1:** trang chủ: tên web, một câu giới thiệu, track theo nhóm (tên, số bài, level có bài).
- [x] **Step 2:** trang track với `generateStaticParams`, `dynamicParams = false`, `generateMetadata` (title, description); thang theo bố cục trong spec; level rỗng một dòng mờ "chưa có bài".
- [x] **Step 3:** `npm run build` → PASS; `out/` có trang cho đúng các track có bài. Kiểm bằng `playwright-cli` ở 360 px và 1280 px: `queue/core` có dòng "chưa có bài" ở L2.
- [x] **Step 4:** commit `feat(web): home and track pages`. **Dừng: Q xem giao diện trước khi làm tiếp.**

### Task 6: Trang bài, nội dung markdown

**Files:**
- Create: `services/markdownRenderer.ts`, `services/impl/UnifiedMarkdownRenderer.tsx`, `src/components/{CodeBlock,Mermaid}.tsx`, `src/app/[group]/[track]/[lesson]/page.tsx`
- Modify: `src/content/compose.ts`
- Test: `web/test/markdown.test.tsx`

**Interfaces:**
- Produces: `interface MarkdownRenderer { render(markdown: string): Promise<{ content: ReactNode; headings: { id: string; text: string }[] }>; highlight(code: string, language: string): Promise<ReactNode> }`; `compose.ts` thêm `getMarkdownRenderer()`.

- [x] **Step 1:** test (dùng `react-dom/server` `renderToStaticMarkup`).

```ts
it("shows angle brackets in code and prose as text", ...)   // "`List<String>`" và khối jsx: output chứa &lt;String, không có thẻ <string>
it("does not emit raw HTML from markdown", ...)             // "<script>alert(1)</script>" không xuất hiện thành thẻ
it("renders unknown and unlabeled fences as plain text", ...)
it("returns h1 and h2 headings with unique ids", ...)       // tiêu đề tiếng Việt, hai tiêu đề trùng nhau
it("hands mermaid fences to the Mermaid component", ...)
```

- [x] **Step 2:** FAIL → viết: remark + gfm + rehype (không `allowDangerousHtml`), shiki theme `dark-plus`, `pre` → `CodeBlock` (nhãn ngôn ngữ, nút "Chép"/"Đã chép"), bảng bọc khung cuộn, sơ đồ `text` không ligature, giãn dòng 1.35.
- [x] **Step 3:** `Mermaid`: `import("mermaid")` động, theme theo giao diện; lỗi thì giữ khối chữ.
- [x] **Step 4:** trang bài: tiêu đề, level, học trước, nội dung, mục trong bài; `generateMetadata` dùng `goal` làm description, có Open Graph.
- [ ] **Step 5:** `npm test && npm run build` → PASS. `playwright-cli` ở 360 px: một bài `database/core#014` (Mermaid) và một bài có sơ đồ ASCII rộng; `document.documentElement.scrollWidth <= 360`. Commit `feat(web): lesson page content`.

### Task 7: Code, quiz, video, điều hướng

**Files:**
- Create: `src/components/{CodeFiles,Quiz,YouTubeEmbed,LessonNav}.tsx` (sidebar dùng lại `Sidebar.tsx`, đã làm sau Task 5)
- Modify: `src/app/[group]/[track]/[lesson]/page.tsx`
- Test: `web/test/lessonParts.test.tsx`

**Interfaces:**
- Consumes: `Lesson`, `MarkdownRenderer`, `Ladder compact`.

- [x] **Step 1:** test render tĩnh.

```ts
it("keeps solution files inside a closed 'Lời giải' block", ...)
it("opens the first non-solution file named in the lesson body, else the first non-solution file", ...)
it("renders each quiz answer hidden", ...)
it("renders no iframe before the reader clicks", ...)     // chỉ nút, không có "youtube" trong src nào
it("renders nothing for a lesson without video or code", ...)
```

- [x] **Step 2:** FAIL → viết. Video: khung 16:9, bấm mới chèn iframe `https://www.youtube-nocookie.com/embed/<id>?autoplay=1`; TikTok là link ngoài. Quiz dùng `<details>`/nút "Xem đáp án"/"Ẩn đáp án". Từ 1100 px: cột danh sách bài (thang thu nhỏ) và mục trong bài; hẹp hơn: nút "Danh sách bài" và khối mục gập.
- [ ] **Step 3:** `npm test && npm run build` → PASS. `playwright-cli`: mở quiz bằng bàn phím, chép code, sang bài sau. Với bản fixture có link YouTube, bấm thấy iframe. Commit `feat(web): code, quiz, video and navigation`.

### Task 8: Dialog miễn trừ

**Files:**
- Create: `src/lib/disclaimer.ts`, `src/components/DisclaimerDialog.tsx`
- Modify: `src/app/layout.tsx`
- Test: `web/test/disclaimer.test.ts`

**Interfaces:**
- Produces: `decideDisclaimer(input: { navigationType: string; referrer: string; host: string; acknowledged: boolean }): { clear: boolean; show: boolean }`.

- [x] **Step 1:** test bảng.

```ts
it.each([
  // tên, navigationType, referrer, acknowledged, clear, show
  ["first visit",             "navigate",     "",                          false, false, true],
  ["from youtube, again",     "navigate",     "https://www.youtube.com/",  true,  true,  true],
  ["reload after accept",     "reload",       "https://www.youtube.com/",  true,  false, false],
  ["back after accept",       "back_forward", "https://www.google.com/",   true,  false, false],
  ["reload before accept",    "reload",       "https://www.youtube.com/",  false, false, true],
  ["internal link new tab",   "navigate",     "https://SITE/java/core",    true,  false, false],
  ["direct visit, has cookie","navigate",     "",                          true,  false, false],
  ["unparsable referrer",     "navigate",     "not a url",                 true,  false, false],
])
```

- [x] **Step 2:** FAIL → viết hàm. Component: chạy một lần mỗi lần tải tài liệu; cookie `cl_ack=1; Path=/; SameSite=Lax` (không `Max-Age`); `<dialog>.showModal()`, mascot `neutral`, câu lưu ý trong spec, nút "Tôi đã hiểu" được focus, link "Giới thiệu"; mọi cách đóng (nút, Esc) qua sự kiện `close` đều ghi cookie.
- [ ] **Step 3:** `npm test && npm run build`; `playwright-cli` kiểm: lần đầu hiện, chuyển trang và reload không hiện, xoá cookie thì hiện lại, Esc đóng, cookie bị chặn vẫn đóng được. Commit `feat(web): disclaimer dialog`.

### Task 9: Link đã công bố, kiểm bản xuất, Vercel, tài liệu

**Files:**
- Create: `web/scripts/links.mjs`, `web/published-links.json` (`[]`), `web/vercel.json`, `web/README.md`
- Modify: `web/package.json`, `AGENTS.md` (mục Layout thêm `web/`), `INDEX.md` (tool `npm run link`)
- Test: `web/test/links.test.ts`, `web/test/export.test.ts`

**Interfaces:**
- Produces: `missingLinks(published: string[], lessonUrls: string[], redirectSources: string[]): string[]`; `npm run link -- java/core/001` in ra đường dẫn bài và ghi vào `published-links.json`; `prebuild` chạy `node scripts/links.mjs check`; `npm run test:export` chạy sau build.

- [x] **Step 1:** test.

```ts
it("reports a published link that no longer exists", ...)
it("accepts it when vercel.json redirects it", ...)
it("does not fail on new unpublished lessons", ...)
// export.test.ts, đọc web/out
it("has one page per non-draft lesson", ...)
it("never mentions the GitHub account or links this repository", ...)   // /lenhuttan97/i không có trong out/**/*.{html,js,txt}
it("shows the CC licence on llm/core 005", ...)                          // trang chứa "CC BY-NC-SA"
```

- [x] **Step 2:** FAIL → viết. `vitest` mặc định loại `export.test.ts`; `test:export` chạy riêng.
- [x] **Step 3:** `web/README.md`: chạy thử, lấy link, đổi tên bài (thêm `redirects` vào `vercel.json`), deploy: project Vercel Root Directory `web`, bật đọc file ngoài Root Directory, tên project và tài khoản không chứa tên GitHub.
- [x] **Step 4:** `npm test && npm run typecheck && npm run build && npm run test:export` → PASS; ghi số trang và dung lượng `out/`.
- [x] **Step 5:** commit `feat(web): published links, export checks and vercel config`.

Kết nối Vercel và push là việc của Q (hoặc làm khi Q yêu cầu). Tiêu chí nghiệm thu 8 chỉ kiểm được sau lần deploy đầu.
