# Web đợt 2: sơ đồ 2D và 3D từ video

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** trang bài hiện lại các sơ đồ đã làm cho video, bấm từng bước.

**Spec:** `docs/specs/2026-12-26-web-publish-design.md`, mục "Sơ đồ từ video (đợt 2)".

**Thay đổi so với spec (Q, 2026-12-26):** không chọn tay. Lấy mọi cảnh đã có thuộc hai loại
`board` kiểu `flow` và `scene-3d`, từ storyboard bản dài. Bài chưa có cảnh thì không có mục sơ đồ;
chạy lại lệnh xuất khi video mới xong.

Hiện có: 184 cảnh (128 `flow`, 56 `scene-3d`) ở 42 bài (`python/core` 30, `llm/core` 12).

## Global Constraints

- Như đợt 1: chữ giao diện ở `src/messages/vi.ts`, màu chỉ ở `tokens.css`, vùng bấm 44 px, dùng được từ 360 px và bằng bàn phím.
- Không hiện lời đọc (`voiceover`); mỗi bước chỉ hiện `t` và `s` của mục.
- Không sửa gì trong `video-engine/`. Web không cần `video-engine/` khi build.
- Không thêm thư viện.

## Dữ liệu

```ts
interface SceneItem { t: string; s?: string; step: number }   // step 0 = có sẵn từ đầu
interface Scene { kind: "flow" | "stack" | "boxes"; title: string; loop?: boolean; items: SceneItem[] }
```

`web/content/scenes/<group>/<track>/<nnn>-<slug>.json` = `Scene[]`, commit vào repo.
`step` tính từ thứ tự các `at`: mục không có `at` là 0; các mục cùng `at` chung một bước.

### Task 1: Xuất cảnh

**Files:** Create `web/scripts/scenes.mjs`, `web/test/scenes.test.ts`, `web/content/scenes/**`; Modify `web/package.json` (`"scenes": "node scripts/scenes.mjs"`).

**Interfaces:** `parseScenes(storyboard: string, lessonBody?: string): Scene[]`; `npm run scenes` đọc `VIDEO_ENGINE` (mặc định `../video-engine`).

- [x] Test: lấy `flow` và `scene-3d`, bỏ layout khác; đánh `step` đúng; `board.loop` → `loop`; `slots` hỏng thì lỗi có tên file; không có `voiceover` trong kết quả.
- [x] Viết, chạy trên máy Q, xem số cảnh ra đúng 184; commit JSON.

### Task 2: Trình bước và trang bài

**Files:** Create `web/src/components/SceneStepper.tsx`; Modify `FsLessonReader.ts` (đọc JSON, thêm `scenes: Scene[]`), `types.ts`, trang bài, `globals.css`, `vi.ts`; Test `web/test/sceneStepper.test.tsx`.

- [x] Test: HTML tĩnh chứa mọi mục (đọc được khi không có JavaScript); nút "Trước", "Tiếp", "bước 1/n"; bài không có cảnh thì không có mục "Sơ đồ"; file JSON của bài không tồn tại thì bỏ qua, JSON sai dạng thì build dừng.
- [x] Mỗi sơ đồ nằm cuối mục bài nó giải thích (đổi theo Q: không còn mục "Sơ đồ" riêng).
- [x] `flow`: các ô đánh số nối mũi tên, ngang trên màn rộng, dọc trên điện thoại.
- [x] `stack`, `boxes`: khối 3D bằng CSS (hai mặt nghiêng), màu từ token; tắt chuyển động khi máy đặt giảm chuyển động.
- [ ] `npm test && npm run typecheck && npm run build`; Q xem ở trình duyệt.

Ghi chú: khối 3D vẽ bằng hai mặt nghiêng (`skew`), không dùng `preserve-3d`, để chữ luôn nét.
