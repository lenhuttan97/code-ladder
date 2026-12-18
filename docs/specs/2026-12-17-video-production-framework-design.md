---
title: Khung sản xuất video bài học (video production framework)
date: 2026-12-17
status: approved         # Q duyệt 2026-12-17
sdd: full                # Q chọn 2026-12-17
phase: plan              # specify → plan → tasks → implement
---

# Khung sản xuất video bài học

## 1. Vì sao

Bản draft TikTok Java #000 (124 s, 1080×1920) bị chê đơn điệu. Xem 18 khung cắt
mỗi 6 s thì thấy năm lỗi:

1. Nội dung chỉ chiếm khoảng 1/3 phía trên khung dọc; nửa dưới trống.
2. Một sơ đồ đứng gần như nguyên khoảng 24 s.
3. Khoảng 5 khung gần như trống (chỉ kicker và một dòng chữ nhỏ).
4. Ảnh minh họa mỗi cái một cỡ, một chỗ, có khi đè nhau: không có ô cố định.
5. Không thấy nhịp chuyển cảnh.

Nguyên nhân gốc: mỗi bài, mỗi agent tự dựng cảnh từ đầu. Không có khung chung,
không có kho tài nguyên, không có kịch bản chi tiết tới mức cảnh, tài nguyên,
SFX và chuyển cảnh.

Mục tiêu: giống tiền kỳ phim hoạt hình. Trước khi làm, mỗi video phải xác định
**có gì** và **cần dựng gì**. Khung không đổi giữa các bài; chỉ tài nguyên và
SFX đổi. Agent khác đọc khung là làm theo được.

## 2. Đã quyết định

| Quyết định | Ngày | Nguồn |
|---|---|---|
| HyperFrames (GSAP bên trong) là engine đợt đầu; Remotion thử ở đợt sau (xem dòng "không phụ thuộc engine") | 2026-12-17 | `2026-12-17-video-engines-research.md` §5 |
| ManimCE cho clip công thức (đã cài, nay ở `video-engine/clips/manim/`); LaTeX chưa cài | 2026-12-17 | Q |
| Three.js cho khối 3D khi 2D không đủ; cài khi có cảnh đầu tiên cần | 2026-12-17 | Q |
| Cách 2: tài liệu + cảnh mẫu dựng sẵn. Sau này lên cách 3 (sinh project từ storyboard) | 2026-12-17 | Q |
| Kho tài nguyên tăng dần theo bài, không cố định | 2026-12-17 | Q |
| Tài liệu bài học ở ngoài; mọi thứ của video nằm trong một package riêng | 2026-12-17 | Q |
| Mascot là lớp phủ tùy chọn, không ảnh hưởng bài giảng | 2026-12-17 | Q |
| Khung **không phụ thuộc engine**: storyboard, tên ô, kho, quy tắc là lõi chung; engine chỉ là bộ dựng. Muốn thử Remotion và có thể đóng gói lõi thành sản phẩm sau này | 2026-12-17 | Q |
| Giấy phép Remotion không là vấn đề (Q làm một mình, Free License) | 2026-12-17 | Q |

## 3. Người dùng và câu chuyện

- **Q (người đọc tài liệu):** mở `tracks/…/<bài>/` chỉ thấy `lesson.md`,
  `quiz.md`, `code/`. Không lẫn file video.
- **Agent làm video:** từ một `lesson.md` đã `verified`, đọc khung, viết
  storyboard, liệt kê tài nguyên, dựng video mà không phải tự nghĩ bố cục, SFX,
  chuyển cảnh.
- **Agent bài sau:** tìm trong kho trước; chỉ dựng cái kho chưa có; dựng xong
  thì thêm vào kho.
- **Q (người duyệt):** duyệt storyboard trên giấy (bảng) trước khi thu giọng và
  render; thấy ngay danh sách cần dựng của bài.

## 4. Phạm vi

### Trong phạm vi

1. **Bộ xương video** cố định cho YouTube (16:9) và TikTok (9:16).
2. **Danh mục cảnh** (scene catalog): mỗi loại cảnh có spec và cảnh mẫu
   HyperFrames dựng sẵn cho cả 16:9 và 9:16.
3. **Lớp luôn có:** nền, kicker, phụ đề, giọng, nhạc nền; mascot tùy chọn.
4. **Bảng âm thanh và chuyển cảnh chung:** sự kiện → SFX → chuyển cảnh, mức âm.
5. **Kho tài nguyên lũy kế** (`library/`) với mục lục và giấy phép.
6. **Mẫu storyboard** cho từng bài, kèm danh sách cần dựng.
7. **Tổ chức lại cấu trúc project:** tách tài liệu bài học và package video.
8. Cập nhật `docs/video-workflow.md`, `docs/video-style.md`, `AGENTS.md`,
   `templates/` theo khung mới.

### Ngoài phạm vi

- Bộ cảnh Remotion: đợt sau bài thử HyperFrames. Dựng **cùng storyboard** của
  bài thử bằng Remotion, so chất lượng, công sức, thời gian render CPU, rồi
  mới quyết engine theo track. Spec này chỉ bảo đảm lõi chung đủ để làm việc đó.
- Đóng gói lõi thành sản phẩm: chưa làm; lõi chỉ cần tách bạch để sau này
  đóng gói được.
- Cách 3 (script sinh project từ storyboard): làm sau, spec riêng.
- Rig mascot (blink, lip-sync, đi, chạy): chỉ ghi vào danh sách cần dựng khi có
  bài cần.
- Video tin tuần (`news/`): dùng lại khung sau, không thiết kế riêng bây giờ.
- Cài VHS, LaTeX, `three`: mỗi cái cài khi có cảnh đầu tiên cần, Q duyệt.
- Làm lại video Java #000: theo memory, pilot đã dừng; chỉ dùng làm bài thử khi
  Q đồng ý.

### Chống mục tiêu (thất bại dù chạy được)

- Khung cứng tới mức mọi video trông y hệt nhau.
- Agent vẫn phải tự quyết bố cục hay SFX cho từng cảnh.
- Kho phình to nhưng không tìm lại được (thiếu tag, thiếu giấy phép).
- Tài liệu bài học lại lẫn file video.

## 5. Yêu cầu

### 5.1 Bộ xương video

- YouTube: Mồi → Tiêu đề → [Khái niệm: Ví dụ/Sơ đồ → Code → Terminal] × N →
  So sánh → Lỗi hay gặp → Tóm tắt → Kêu gọi.
- TikTok: Mồi (≤ 3 s) → 1 khái niệm → Code hoặc kết quả → Lỗi hoặc cú lật →
  Tóm tắt → Kêu gọi.
- Video `beginner` (L0) bỏ cảnh `code`, `terminal`, `mistake` có code; dùng
  `analogy` thay thế (theo `docs/video-style.md`).

### 5.2 Danh mục cảnh

| id | Cảnh | Nguồn dựng | Ô tài nguyên |
|---|---|---|---|
| `hook` | câu hỏi, con số gây bất ngờ | SplitText, `code-slice-hero` | text, number, icon |
| `title` | thẻ tiêu đề, thẻ chương | `hw-title` | kicker, title |
| `analogy` | ví dụ đời thường | SVG + GSAP | illustration ×1–3, label |
| `diagram` | sơ đồ dựng dần | tự dựng (registry thiếu, xem §7); `flowchart`, `flowchart-vertical` | node[], edge[], icon[] |
| `code` | gõ code, highlight dòng, màu cú pháp VS Code | `code-typing` (16:9); bản 9:16 tự dựng | file trong `code/`, dòng highlight, kết quả chạy (tùy chọn) |
| `terminal` | lệnh và output thật | `code-terminal-run` hoặc clip VHS | lệnh, stdout từ chạy thật |
| `compare` | X và Y cạnh nhau | `comparison-split` | 2 × (icon, code hoặc ý) |
| `mistake` | bản sai → lỗi → bản sửa | `code-diff` | code sai, lỗi thật, code đúng |
| `stat` | số lớn, biểu đồ | `data-chart` | số, đơn vị, dữ liệu |
| `formula` *(tùy chọn)* | công thức biến hình | clip ManimCE `.mov` alpha | clip |
| `scene-3d` *(tùy chọn)* | khối 3D | Three.js, seek theo `t` | model, tham số |
| `react` | phản ứng của mascot 2–3 s (khoảnh khắc hài, bất ngờ; Q 2026-12-18) | SVG mascot `video-engine/brand/mascot/` + GSAP | biểu cảm/tư thế, một câu chữ ngắn |
| `summary` | gom các ý đã nói | timeline gom khối | 3–5 ý |
| `cta` | kêu gọi, bài kế tiếp | `logo-outro` | tên bài kế |

Mỗi loại cảnh có cột `engine` (mặc định `hyperframes`, xem §5.6c).

Mỗi loại cảnh có một spec gồm: mục đích, bố cục 16:9 và 9:16, ô tài nguyên
(tên, kiểu, cỡ, vị trí), vào/ra cảnh, chuyển cảnh mặc định, mốc SFX, khoảng
thời lượng, biến thể cho `beginner` và `tech`.

Thêm loại cảnh mới cần Q duyệt.

### 5.3 Quy tắc cứng mọi cảnh

Số liệu tham khảo (`2026-12-17-reference-videos.md`): Fireship evergreen 4,2
lần cắt cứng/phút, shot trung bình 14,3 s; Fireship tin tức 3,1 s/shot;
explainer 2–10 s/đoạn, đẹp nhất 3–5 s (chưa xác minh). Vì vậy tách hai khái
niệm: **cảnh** (đổi loại cảnh, có chuyển cảnh) và **nhịp** (thay đổi hình bên
trong cảnh, không cắt).

- **Bố cục 9:16 của kênh** (Q duyệt 2026-12-18, thay vùng an toàn chung của
  `vertical.md` vì vùng đó làm nội dung lệch trái và chỉ chiếm nửa trên):
  y 0–240 chỉ nền; y 240–1380 nội dung, cột giữa x 120–960 (tâm x=540), chữ cần
  đọc giữ x ≤ 888; y 1400–1520 phụ đề, căn giữa; y 1540–1920 chỉ nền. Cảnh báo
  `outside_safe_zone` của `npx hyperframes check` cho phần trong vùng này được
  chấp nhận có chủ đích.
- Bảng màu: "xanh đêm" (phương án A, Q chọn 2026-12-18), chi tiết trong
  `docs/video-style.md`.
- Hình chính chiếm ≥ 60% khung; khổ dọc lấp kín từ mép tới mép vùng an toàn,
  không có hình nhỏ lơ lửng.
- Khung đầu tiên (frame 0) không được trống: có chủ thể hoặc tiêu đề ngay.
- Nhịp: mỗi 3–5 s có một thay đổi hình theo đúng từ đang đọc (khối mới,
  highlight, zoom, đếm số). Không đứng yên quá 4 s (TikTok: 3 s).
- Thời lượng một cảnh: TikTok 6–12 s, YouTube 10–25 s; dài hơn thì tách cảnh.
- Code hiện theo dòng (gõ từng dòng hoặc hiện từng khối), không gõ từng ký tự;
  dòng hiện ra đúng lúc lời đọc nhắc tới.
- Phụ đề: 3–5 từ mỗi trang, từ đang đọc tô màu accent `#4FC3F7`, nằm trong vùng an toàn
  phía dưới, không trùng hàng với nhãn trên màn hình.
- Con số trên màn hình phải có trong kịch bản và có nguồn.
- Nhịp phải đến từ nội dung (khối mới, highlight, số đổi, dòng code). Trang trí
  (dải màu, vòng tròn trượt vào) không được dùng làm nhịp (Q, 2026-12-18).
- Màu nhấn (accent) chỉ một điểm mỗi khung, trên thứ đang nói tới; không dùng làm dải
  trang trí. Mỗi cảnh một nền liền màu phủ kín khung; không có dải đen hay dải
  màu ghép ở mép (Q, 2026-12-18).
- Ảnh, icon chỉ đặt vào ô của loại cảnh; không đặt tự do.
- Mỗi lần đổi cảnh có một chuyển cảnh theo bảng §5.4.
- Chỉ dùng chuyển cảnh chạy được trên CPU (HTML/CSS/GSAP); không dùng chuyển
  cảnh shader WebGL.
- Font từ `brand/fonts/`; mọi chữ trên màn hình bằng tiếng Việt.

### 5.4 Âm thanh và chuyển cảnh

Theo `2026-12-17-asset-sources.md` §2:

| Sự kiện | SFX | Chuyển cảnh |
|---|---|---|
| đổi phần | whoosh (đỉnh đúng khung cắt) | slide / whip-pan-cut |
| phần tử hiện ra | pop (nhẹ) | — |
| lộ kết quả, con số | riser → impact | zoom |
| kết quả đúng | ding | — |
| bản sai | buzz (nhẹ, tông thấp) | — |
| gõ code | typing rất nhẹ; bỏ khi đang đọc từng dòng | — |
| cùng chủ đề, cảnh kế | không SFX | fade-through / match-cut |

- Bản cuối ≈ −14 LUFS, true peak ≤ −1,5 dBTP (lấy mức chặt hơn của hai báo cáo).
- Nhạc nền thấp hơn giọng 18–20 dB khi có giọng; ducking 6–12 dB; không dùng
  nhạc có lời; một bản nhạc cho cả video.
- Whoosh dài 400–500 ms, đỉnh rơi đúng khung cắt (chưa xác minh).
- Tối đa 1 SFX mỗi 4–5 s; không SFX ở hai lần cắt liền nhau; SFX không to hơn
  giọng; mỗi SFX gắn với một sự kiện trên hình.

### 5.5 Kho tài nguyên lũy kế

- Một chỗ cho mọi tài nguyên dùng lại: sfx, bgm, icons (tech, ui),
  illustrations, photos, cảnh phụ (clip Manim, clip VHS).
- Mỗi tài nguyên có một mục trong mục lục: `id`, `type`, `tags`, `license`,
  `source_url`, `attribution_required`, `monetized_ok`, `first_used_lesson`,
  `last_verified`, `file`.
- Đặt tên `<type>__<subtype>__<descriptor>__v<n>.<ext>`.
- Không có metadata thì không vào kho. Không sửa đè: thay bản thì tăng `v`.
- Tài nguyên chỉ hợp một bài vẫn vào kho, tag `one-off`.
- **File media của kho không vào git** (Q, 2026-12-18; repo GitHub đang PUBLIC,
  nhiều giấy phép cấm phân phối lại file gốc). Chỉ commit metadata:
  `index.json`, `credits.md`, `CHANGELOG.md`, `README.md`. Máy khác tải lại theo
  `source_url` trong `index.json` (script tải lại: việc sau).
- Tài nguyên cần ghi nguồn được ghi vào `credits.md`; bài dùng chúng phải đưa
  credit vào mô tả video.
- Ưu tiên CC0. Logo công nghệ chỉ dùng để nói về công nghệ đó, không sửa màu
  hay kéo méo.
- Item lấy từ registry HyperFrames được lưu hẳn vào repo (vì `add` cần mạng) và
  ghi nguồn, kể cả khi registry không ghi giấy phép.

### 5.6 Storyboard từng bài

- Một bảng, mỗi cảnh một dòng: `#`, cảnh (id danh mục), lời đọc, tài nguyên
  (id trong kho, hoặc `NEW:<mô tả>`), SFX, chuyển cảnh, thời lượng.
- Mỗi cảnh có các nhịp: từ neo trong lời đọc → thay đổi hình (cột "neo" giống
  `visual_sync_anchor` trong shot list tham khảo).
- Bảng SFX dạng cue sheet: `#`, nguồn (id), mô tả, bắt đầu (từ neo), kết thúc,
  ghi chú (theo mẫu sound cue sheet trong báo cáo tham khảo).
- Cuối bảng: **Danh sách cần dựng** = mọi `NEW:`. Dựng xong thì vào kho, thay
  `NEW:` bằng id.
- Q duyệt storyboard trước bước thu giọng (bước 1b của workflow).

### 5.6b Lõi không phụ thuộc engine

- Storyboard có định dạng máy đọc được (bảng markdown + khối dữ liệu theo một
  schema có phiên bản), không chứa HTML, CSS hay JSX.
- Mỗi loại cảnh định nghĩa ô bằng tên trung tính (`title`, `code.file`,
  `code.highlight`, `nodes[]`…). Engine nào cũng phải đọc đúng các tên đó.
- Kho tài nguyên, bảng âm thanh, quy tắc nhịp không nhắc tới engine.
- Mỗi engine là một thư mục cảnh riêng, cài đặt cùng danh mục cảnh và cùng ô.
- Kiểm tra (§6.5) chạy trên storyboard và kho, không phụ thuộc engine.

### 5.6c Dùng điểm mạnh của từng engine (ghép lai)

Q muốn lấy điểm mạnh của cả hai engine để video tốt nhất (2026-12-17).

- **Một bộ ghép, nhiều bộ sinh clip.** HyperFrames là bộ ghép: giữ timeline
  của cả video, giọng, nhạc nền, SFX, phụ đề, chuyển cảnh giữa các cảnh. Remotion,
  ManimCE, Three.js, VHS là bộ sinh clip: render một cảnh thành clip (có kênh
  alpha khi cần), HyperFrames đặt clip đó vào cảnh như lớp video.
- **Engine chọn theo loại cảnh, không theo track.** Danh mục cảnh có cột
  `engine`. Mặc định `hyperframes`. Một loại cảnh chỉ chuyển sang engine khác khi
  bài so sánh (bake-off) trên cùng storyboard cho thấy tốt hơn rõ.
- Ứng viên đã biết: cảnh `code` và `mistake` thử Remotion + Code Hike; `formula`
  là ManimCE; `scene-3d` là Three.js; `terminal` có output thật là VHS.
- **Đồng bộ thời gian:** clip nhận thời lượng và mốc nhịp từ storyboard (từ neo
  → giây, lấy từ transcript), nên clip ngoài vẫn khớp lời đọc.
- **Chi phí:** mỗi engine thêm vào là một toolchain phải giữ. Chỉ thêm khi
  bake-off chứng minh lợi ích.
- Remotion xuất clip có alpha (ProRes 4444 hoặc WebM VP8/VP9): (chưa xác minh),
  kiểm ở bước plan.

### 5.7 Cấu trúc project

```
roadmap/  tracks/  news/       tài liệu (Q đọc)
  tracks/<track>/L<n>-<level>/<nnn>-<slug>/   lesson.md  quiz.md  code/   (không còn video/)
video-engine/                  package video, tự chứa
  productions/<track>/<nnn>-<slug>/           phần video của từng bài
    youtube.md  tiktok.md  storyboard.md  assets/  youtube/  tiktok/
  schema/                      lõi chung: schema storyboard, danh mục cảnh + tên ô (có phiên bản)
  scenes/<id>/spec.md          spec từng loại cảnh (trung tính)
  scenes/hyperframes/          cảnh mẫu + _kit cho HyperFrames (đợt đầu)
  scenes/remotion/             cảnh mẫu Remotion (đợt sau)
  library/                     kho lũy kế + index + credits
  brand/                       avatar, mascot, font, màu
  clips/manim/  clips/three/   sinh clip ngoài (thay video-engine/manim/, scenes-3d/)
  voice/                       TTS (dời từ voice/)
  tools/                       script kiểm tra của package video
  out/                         bản render (gitignore)
templates/  docs/  tools/      dùng chung
```

- Mỗi thư mục trong `video-engine/` có `README.md` ghi đúng một nhiệm vụ.
- `lesson.md` trỏ tới video qua front matter `video:`; production trỏ về
  `lesson.md` bằng đường dẫn.
- Mẫu `storyboard.md` và `scene-spec.md` nằm trong `video-engine/` (thuộc về
  video), không nằm trong `templates/` gốc (Q xác nhận 2026-12-17).

## 6. Tiêu chí chấp nhận

1. `tracks/` không còn file nào thuộc video; mọi đường dẫn trong docs, script,
   `AGENTS.md` trỏ đúng chỗ mới; `voice/tts.py` và `build_mascot.py` chạy được
   ở vị trí mới.
2. Mỗi id trong §5.2 có `scenes/<id>/spec.md` (bố cục cả hai khổ) và cảnh mẫu
   **1080×1920** render được, `npx hyperframes check` không lỗi (trừ `formula`,
   `scene-3d`: chỉ cần spec cho tới khi có bài cần). Cảnh mẫu 1920×1080 là đợt
   hai, làm sau bài thử (Q chọn TikTok trước, 2026-12-17).
3. Ảnh snapshot mỗi cảnh mẫu đạt §5.3 (hình chính ≥ 60%, không khung trống).
4. `library/` có mục lục, `credits.md`, và đợt tài nguyên đầu: SFX cho mọi sự
   kiện §5.4, ít nhất 1 nhạc nền CC0, logo công nghệ cho các track hiện có.
5. Một script kiểm tra báo lỗi khi storyboard dùng id không có trong kho, còn
   `NEW:` chưa dựng, hoặc tài nguyên có `monetized_ok: false`.
6. Một bài thử **L1 mới có code** (Q chọn 2026-12-17; bài cụ thể chọn ở bước
   plan) đi trọn khung: `lesson.md` verified → storyboard → video TikTok render
   được, có đủ các cảnh `hook`, `diagram` hoặc `analogy`, `code`, `terminal`,
   `mistake`, `summary`, `cta`; đạt −14 LUFS ± 1; Q duyệt là không đơn điệu.
7. `docs/video-workflow.md` mô tả quy trình mới đủ để một agent chưa đọc hội
   thoại này làm theo.

## 7. Trường hợp biên và lỗi

- **Bài không có code** (L0): bộ xương bỏ cảnh code; storyboard không được còn
  `code`/`terminal`.
- **Code quá dài cho khung dọc:** cảnh `code` cắt theo đoạn highlight; không thu
  nhỏ chữ dưới cỡ tối thiểu của `vertical.md`.
- **Output code thay đổi** (số đo thời gian, địa chỉ bộ nhớ): lấy output từ một
  lần chạy thật, ghi lại cùng lệnh; không bịa số.
- **Tài nguyên mất giấy phép** (nguồn đổi điều khoản): đánh dấu `deprecated`;
  script kiểm tra chặn bài mới dùng nó.
- **Registry thiếu khung 9:16** (block code, chuyển cảnh): cảnh mẫu tự dựng bản
  9:16, không scale bản 16:9.
- **Không có mạng:** mọi thứ cần render đã nằm trong repo.
- **Nhánh `feat/dsa-track` đang mở:** cùng sửa `AGENTS.md`,
  `docs/video-workflow.md`, `templates/lesson.md`. Q chọn (2026-12-17): dời cấu
  trúc **trước**, nhánh DSA rebase lên sau và tự xử lý conflict đường dẫn
  (rebase nhánh đã push cần Q duyệt `--force-with-lease`).

## 7b. Quyết định của lead (Q xem lại khi duyệt)

- **Ô tài nguyên có hợp đồng dữ liệu ngay từ cách 2.** Mỗi ô trong cảnh mẫu là
  một phần tử có `data-slot="<tên>"` (bên Remotion là prop cùng tên); tên ô
  lấy từ `schema/`, không đặt riêng trong từng engine. Storyboard ghi giá trị theo đúng
  tên ô. Lý do: lên cách 3 không phải viết lại cảnh.
- **Một bộ kit dùng chung** trong `video-engine/scenes/hyperframes/_kit/`: lưới vùng an toàn
  16:9 và 9:16, lớp phụ đề, kicker, helper chuyển cảnh, token màu và font. Mỗi
  production chép kit vào project của nó lúc tạo, nên project vẫn tự chứa và
  render không cần mạng.
- **Kiểm tra tự động + người duyệt.** Script trong `video-engine/tools/` đo trên
  ảnh snapshot: khung trống (gần như một màu) và tỉ lệ vùng có nội dung so với
  vùng an toàn. "Hình chính" của cảnh code là cả khối code (panel). Đánh giá
  "không đơn điệu" là Q duyệt bằng mắt.
- **Âm lượng:** cả hai bản YouTube và TikTok cùng đích −14 LUFS ± 1, true peak
  ≤ −1,5 dBTP. Trộn và ducking trong HyperFrames (lane `<audio>`), rồi một bước
  master cuối bằng FFmpeg `loudnorm`, đo lại sau đó.
- **Tải tài nguyên:** tải file vào kho không phải là cài công cụ, không cần Q
  duyệt từng file. Mỗi file phải mở trang giấy phép gốc lúc tải và ghi
  `last_verified`; giấy phép "(chưa xác minh)" trong báo cáo nghiên cứu không
  được chép thẳng. Cài công cụ (VHS, LaTeX, `three`) vẫn cần Q duyệt.
- **Dời file bằng `git mv`** để giữ lịch sử. Thay đổi chưa commit
  (`video-engine/manim/`, `brand/fonts/`, `tracks/java/.../video/`) được commit
  riêng trước khi dời.
- **Logo đợt đầu** chỉ cho các track đã có bài hoặc sắp có bài; còn lại vào khi
  bài cần.

## 8. Còn mở

- Bài L1 cụ thể cho tiêu chí 6 (chọn ở bước plan).
- Đổi avatar kênh và mascot sang tông xanh: để sau (Q, 2026-12-18).
- Cài LaTeX (bộ nào) khi có bài cần công thức.
- Phần lớn con số ở §5.3–5.4 có nguồn nhưng "(chưa xác minh)"; bài thử
  (tiêu chí 6) là nơi chỉnh lại.

## 9. Nguồn

- `docs/specs/2026-12-17-video-engines-research.md`
- `docs/specs/2026-12-17-asset-capabilities.md`
- `docs/specs/2026-12-17-asset-sources.md`
- `docs/specs/2026-12-17-reference-videos.md`
- `docs/video-style.md`, `docs/video-workflow.md`
