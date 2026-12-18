# Bàn giao: khung sản xuất video (dừng ngày 2026-12-18)

Đọc file này trước, rồi tới plan và spec. Mọi trạng thái dưới đây do lead
(Claude Code, t1c) kiểm lại bằng lệnh thật lúc dừng; báo cáo của worker không
được tính là bằng chứng.

- Spec (Q đã duyệt): `docs/specs/2026-12-17-video-production-framework-design.md`
- Plan + bảng Progress: `docs/plans/2026-12-17-video-production-framework-plan.md`
- Nghiên cứu nền: `docs/specs/2026-12-17-{video-engines-research,asset-capabilities,asset-sources,reference-videos}.md`

## 1. Cách làm việc Q đã chọn

- SDD mức **full**. Spec và plan đã duyệt; đang ở bước implement.
- Làm thẳng trên nhánh `master`. **Chưa commit gì.** Chỉ commit khi Q bảo, stage
  từng đường dẫn (không `git add .`).
- Lead (Claude Code) điều phối; hai worker OpenCode qua `hc` (đọc `hc --skill`
  trước khi dùng; id terminal đổi theo phiên, tìm bằng `hc ls --table`):
  - worker A (hôm nay `t1d`): dời cấu trúc, kit, cảnh HyperFrames.
  - worker B (hôm nay `t1g`): lõi chung (`schema/`, `templates/`), `tools/`, `library/`.
  - Hai worker không chạm vùng của nhau. Không commit, không subagent, không cài gì.
- Cổng chất lượng mỗi task: lead chạy lại lệnh kiểm tra trong plan, xem diff,
  xem khung hình đơn (không chỉ contact sheet), rồi mới giao task tiếp. Sau mỗi
  task qua review: tick plan + cập nhật bảng Progress.
- Q duyệt bằng mắt từng nhóm cảnh (Task 8). Q xem **khung đơn**, không chỉ ảnh ghép.

## 2. Quyết định đã chốt (đều đã ghi vào spec/plan)

| Quyết định | Ở đâu |
|---|---|
| HyperFrames là bộ ghép; Remotion/Manim/Three.js/VHS chỉ sinh clip; engine chọn theo loại cảnh (cột `engine`) | spec §5.6c |
| Lõi không phụ thuộc engine (catalog, storyboard, kho, quy tắc) để sau đóng gói | spec §5.6b |
| Làm 9:16 trước; 16:9 là đợt sau. Bài thử: một bài L1 mới có code | spec §6 |
| `tracks/` chỉ có tài liệu; mọi thứ video trong `video-engine/` | spec §5.7 |
| Bố cục 9:16 của kênh: nội dung y 240–1380, cột giữa x 120–960 (chữ ≤ 888); phụ đề y 1400–1520; chấp nhận cảnh báo `outside_safe_zone` trong vùng này | spec §5.3, plan Global Constraints |
| Bảng màu "night" (phương án A): night `#0F1B2D`, card `#17283F`/`#1E3350`, code `#0A1422`, text `#E8EEF7`, muted `#93A6C2`, accent `#4FC3F7`, warn `#FFC857` | `docs/video-style.md` |
| Mỗi cảnh một nền liền màu phủ kín; không dải đen ở mép, không dải màu trang trí; nhịp chỉ từ nội dung; một accent mỗi khung | spec §5.3 |
| File media trong `video-engine/library/` không vào git (repo PUBLIC); chỉ commit `index.json`, `credits.md`, `CHANGELOG.md`, `README.md` | spec §5.5, `.gitignore` |
| Plan nằm trong `docs/plans/`, spec trong `docs/specs/` | memory |
| ManimCE 0.22.1 đã cài (`video-engine/clips/manim/`), LaTeX chưa | `AGENTS.md` |
| Avatar và mascot giữ màu cũ (coral); đổi sang tông xanh để sau | spec §8 |
| Nhánh DSA: Q tự rebase sau | — |

## 3. Trạng thái từng task (lead kiểm lúc dừng)

| Task | Trạng thái | Bằng chứng / việc còn lại |
|---|---|---|
| 1 | một phần | đã chọn `master`; chưa commit |
| 2 Dời cấu trúc | xong | rename trong `git status`; `find tracks -path '*/video*'` rỗng; `tts.py --help`, manim `checkhealth` chạy ở chỗ mới |
| 3 Catalog + mẫu | xong | `video-engine/schema/scene-catalog.json` 13 cảnh; `video-engine/templates/{storyboard,scene-spec}.md` |
| 4 Kiểm tra storyboard | xong | `cd video-engine/tools && uv run python -m unittest` → `OK` (41 test cả gói) |
| 5 Kho | một phần | `uv run python -m video_tools.library check` → `OK: 9 tài sản`. Còn thiếu **whoosh, typing, BGM** (xem `video-engine/out/candidates/READ.md`). Nghi vấn: `sfx__ui__ding-success__v1` dài 0.04 s (là tiếng click, không phải ding); nguồn SFX là mirror GitHub bên thứ ba `Mcamento8/open-game-sfx-in…` (ghi là Kenney/OGA CC0), nên kiểm lại nguồn gốc |
| 6 Kit | xong | `_kit/kit.css` có token "night" + bố cục mới |
| 7 frame_check | xong | test OK; draft Java #000 ra exit 1 đúng lỗi spec §1; vùng đo đã theo bố cục mới |
| 8a title/hook/summary/cta | **sửa tiếp** | `uv run python -m video_tools.frame_check ../out/gallery.mp4 --format tiktok` → rc=1: `[0s] khung trang`, `[0s–21s]` và `[24s–48s]` coverage < 0.60, `[25s–29s]` đứng yên. Mắt: `title` gần trống (chữ không đạt ≥ 50% vùng nội dung), `cta` là thẻ nhỏ ở trên. **Worker báo "frame_check exit 0" là sai** |
| 8b diagram/analogy | diagram xong, **analogy sửa tiếp** | ở giây 6 `analogy` không có hình minh họa, chỉ một vạch dọc |
| 8c code/mistake/compare, 8d terminal/stat, 8e formula/scene-3d (chỉ spec) | chưa làm | |
| 9 scaffold + master âm | chưa làm | |
| 10 docs workflow mới | chưa làm | |
| 11 bài thử L1 | chưa làm | Q chọn bài khi tới |

Ảnh để xem nhanh (không vào git): `video-engine/out/gallery.mp4` (48 s, 6 cảnh ×
8 s), `video-engine/out/gallery-<id>.png` (khung đơn ở giây 6 mỗi cảnh),
`video-engine/out/spike-title.png`, `spike-diagram.png` (mẫu bố cục Q duyệt),
`video-engine/out/palettes.png`.

## 4. Việc tiếp theo (theo thứ tự)

1. Giao worker A sửa 8a + `analogy`: không có khung 0 trống; `title` khối chữ
   ≥ 50% vùng nội dung; `cta` lấp vùng nội dung; `analogy` một hình lớn ≥ 480 px
   mỗi lúc. Tiêu chí đạt: `frame_check out/gallery.mp4` exit 0 do **lead** chạy, rồi
   lead xem từng `gallery-<id>.png`, rồi Q duyệt.
2. Song song giao worker B hoàn tất Task 5: whoosh (0.40–0.50 s), typing loop
   3–5 s, ding thật (≤ 1.2 s), một BGM CC0 không lời 60–180 s; chỉ nguồn mà đọc
   được văn bản giấy phép; kiểm lại nguồn gốc mirror `Mcamento8`. Nếu curl bị chặn
   ở mọi nguồn CC0, hỏi Q tải tay bằng trình duyệt rồi để file vào
   `video-engine/library/` (worker chỉ ghi metadata).
3. Sau 8a/8b đạt: 8c (`code`, `mistake`, `compare`), 8d (`terminal`, `stat`),
   8e (spec `formula`, `scene-3d`). Mỗi nhóm: lead `frame_check` + xem khung đơn
   + Q duyệt.
4. Task 9, 10, 11 theo plan.
5. Việc ghi sổ để sau: script tải lại media của kho theo `source_url` (vì media
   không vào git); đổi avatar/mascot sang tông xanh (chờ Q).

## 5. Lưu ý để không lặp lỗi

- `npx hyperframes check` ok **không** có nghĩa là cảnh đạt: 3 lần cảnh qua
  `check` nhưng sai bố cục (thẻ nhỏ góc trên, nửa dưới trống). Luôn chạy
  `frame_check` và xem khung đơn.
- Worker dễ tự thêm trang trí (dải màu, vòng tròn, cột đen) để "lấp chỗ trống"
  hoặc "tạo nhịp": cấm, theo spec §5.3.
- Worker từng báo sai kết quả lệnh. Lead luôn tự chạy lại.
- Worker đặt ngưỡng: không được chỉnh ngưỡng `frame_check` để cho video qua; sửa cảnh.
- Lệnh grep ở Task 2 bước 3 của plan bắt nhầm đường dẫn mới `video-engine/voice/`;
  dùng grep có lọc (xem bảng Progress).
- `gallery/compositions/*.html` là bản chép của `scenes/hyperframes/<id>/<id>.html`:
  sửa bản gốc rồi chép lại.
- `video-engine/scenes/hyperframes/spike-layout/` và `kit-demo/` là project thử,
  giữ làm tham chiếu; xóa được khi gallery đạt (hỏi Q).

## 6. Trạng thái git lúc dừng

Chưa commit. Thay đổi đang treo gồm cả phần Q sửa từ trước (`AGENTS.md`,
`docs/references.md`, `docs/video-style.md`, `docs/video-workflow.md`,
`news/…`) lẫn phần của khung video. Khi Q muốn commit, đề xuất tách:

1. `docs(video): add video framework research, spec and plan` — `docs/specs/2026-12-17-*.md`, `docs/plans/`.
2. `refactor(video): move all video files into video-engine` — các rename + `AGENTS.md`, `README.md`, `templates/lesson.md`, `docs/video-*.md`, `.gitignore`, `video-engine/*/README.md`, `video-engine/clips/manim/` (không `.venv`).
3. `feat(video): add scene catalog, storyboard and frame checks` — `video-engine/schema/`, `templates/`, `tools/`.
4. `feat(video): add hyperframes kit and scene templates` — `video-engine/scenes/`.
5. `feat(video): add asset library metadata` — `video-engine/library/{index.json,credits.md,CHANGELOG.md,README.md}`.

Phần của Q (`docs/references.md`, `news/…`) và `.claude/worktrees/` không nằm
trong các commit trên.
