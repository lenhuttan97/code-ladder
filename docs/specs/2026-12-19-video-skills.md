# Spec (light): ba skill cho quy trình làm video

Date: 2026-12-19 · Level: light · Status: approved (Q, 2026-12-20: quy trình Step 1–22, luật chuyển bước, PLAN theo video)

## Mục tiêu

Chốt quy trình đã làm ra ba video mẫu (`out/demo/gallery.mp4`,
`out/demo/java-core-019-hashmap-tiktok.mp4`, `out/demo/java-core-019-hashmap-youtube-sample.mp4`)
thành ba skill. Video sau chỉ cần làm theo skill, không phải dò lại spec, plan
và lịch sử hội thoại.

Skill dùng chung cho Claude Code và OpenCode: viết một lần trong
`.claude/skills/<name>/SKILL.md` (OpenCode đọc thư mục này trực tiếp, xem
`AGENTS.md`, "Agent files"). Worker dùng model miễn phí, nên mỗi bước phải có
lệnh, đường dẫn và tiêu chí đạt cụ thể.

## Ba skill

| Skill | Vào | Ra |
|---|---|---|
| `video-script` | `lesson.md` đã `verified`, định dạng (video ngắn / video dài) | kịch bản lời đọc `assets/voice-<fmt>.txt` theo đoạn bắt buộc, kèm ghi chú cảnh cho từng đoạn |
| `video-storyboard` | kịch bản | `STORYBOARD.md` qua `check_storyboard`: mỗi đoạn một cảnh trong `scene-catalog.json`, slot, bố cục 9:16 hoặc 16:9, chuyển cảnh, SFX, danh sách tài nguyên cần lấy (`NEW:`) kèm nguồn và giấy phép |
| `video-build` | storyboard đã duyệt | MP4 đã master (và `.srt` cho video dài), qua mọi kiểm tra trong mục "Tiêu chí đạt của một video" |

Mỗi skill có: khi nào dùng, đầu vào bắt buộc, các bước có lệnh, tiêu chí đạt,
lỗi thường gặp, mẫu giao việc cho worker (lead giao, worker làm, lead kiểm; 3
lần lỗi chuyển subagent Sonnet). Skill trỏ tới `docs/video-style.md` và
`docs/video-workflow.md`, không chép lại.

## Quy trình (Q duyệt trước khi viết skill)

Một chuỗi bước liền mạch, từ bài học tới file đăng. Lead giao việc chi tiết,
worker làm, lead kiểm bằng lệnh và ảnh khung. ⛔ = điểm dừng chờ Q duyệt.

```
Step 1 → 2 → 3 → 4 ⛔ → 5 → 6 → 7 → 8 → 9 → 10 → 11 ⛔ → 12 → 13 → 14 → 15 → 16 → 17 → 18 → 19 → 20 → 21 → 22 ⛔ → HOÀN THÀNH
└── video-script ──┘   └──────── video-storyboard ──────┘   └──────────────────── video-build ────────────────────┘
```

### Mỗi video chạy SDD full, có PLAN theo dõi step

Mỗi video là một lần chạy SDD **full** (https://specdriven.ai/). Các pha SDD
khớp với các step và điểm ⛔:

| Pha SDD | Step | Sản phẩm | Checkpoint |
|---|---|---|---|
| Constitution | — | `AGENTS.md`, `docs/video-style.md`, `docs/video-workflow.md`, spec này | có sẵn |
| Specify + Clarify | 1–4 | kịch bản `assets/voice-<fmt>.txt` (cái gì, cho ai, ý chính, CTA) | ⛔ Step 4 |
| Plan | 5–11 | `STORYBOARD.md` (cảnh, tài nguyên, bố cục, camera, chuyển cảnh, SFX) | ⛔ Step 11 |
| Tasks | — | bảng step 12–22 trong `PLAN.md`, mỗi dòng một việc giao được | cùng ⛔ Step 11 |
| Implement | 12–22 | dự án HyperFrames, MP4, `.srt` | ⛔ Step 22 |

**File trạng thái**: `video-engine/productions/<group>/<track>/<nnn>-<slug>/PLAN-<fmt>.md`,
tạo ở Step 1 từ mẫu `video-engine/templates/video-plan.md` (viết cùng skill).
Một video ngắn và một video dài của cùng bài là hai plan riêng.

Nội dung `PLAN-<fmt>.md`:

- Đầu file: bài học, định dạng, step hiện tại, trạng thái chung
  (`in-progress` / `blocked` / `done`), ngày cập nhật.
- Bảng 22 step: `Step | Việc | Ai | Trạng thái | Lần thử | Bằng chứng | Ghi chú`.
  Trạng thái một trong: `todo`, `doing`, `done`, `failed`, `waiting-Q`, `skipped`
  (chỉ Step 21 với video ngắn).
- Nhật ký quyết định của Q ở mỗi ⛔ (ngày, đồng ý / yêu cầu sửa gì).

Luật cập nhật:

1. Ai bắt đầu một step thì đặt `doing`; xong thì lead (không phải worker) đặt
   `done` và dán bằng chứng (dòng lệnh in ra, đường dẫn ảnh khung).
2. Chưa đạt: đặt `failed`, tăng "Lần thử", ghi lỗi nguyên văn; lần thử 3 thì ghi
   "chuyển Sonnet".
3. Tới ⛔: đặt `waiting-Q`; Q trả lời thì ghi vào nhật ký rồi đặt `done` hoặc
   quay về step Q chỉ ra (các step từ đó về sau trở lại `todo`).
4. Mỗi lần mở lại phiên, đọc `PLAN-<fmt>.md` trước và tiếp từ step đang `doing`
   / `todo` đầu tiên.

### Luật chuyển bước

1. **Bắt đầu một step** khi step trước đã "Xong" (cột "Xong khi") và lead đã
   kiểm lại bằng chính lệnh đó (không tin báo cáo suông của worker).
2. **Sang step sau** chỉ khi mọi điều kiện ở cột "Xong khi" đúng, có bằng
   chứng (dòng lệnh in ra, ảnh khung). Thiếu một điều kiện là chưa xong.
3. **Chưa đạt**: làm theo cột "Chưa đạt thì" (quay về step được ghi). Một worker
   làm hỏng cùng một step 3 lần: chuyển step đó cho subagent Sonnet.
4. **Điểm ⛔**: dừng, gửi Q bằng chứng của các step trước; chỉ đi tiếp khi Q
   đồng ý. Q yêu cầu sửa: quay về step Q chỉ ra (mặc định ghi ở cột "Chưa đạt thì").
5. **Không nhảy cóc**: không render (Step 18) trước khi Step 17 xong; không chạy
   `xfade` (16) trước `retime` (15); chạy `xfade` đúng 1 lần (lần 2 bị từ chối).
6. **HOÀN THÀNH** một video khi: Step 22 xong và Q duyệt; có file
   `video-engine/out/<group>/L<n>-<level>/<group>-<track>-<nnn>-<slug>-<fmt>.mp4` (video dài có thêm
   `.srt` cùng tên); `lesson.md` chuyển trạng thái `recorded`. Đăng video là
   việc của Q (ngoài quy trình này).

### Các step

| Step | Skill | Việc | Ai | Lệnh / cách làm | Xong khi (→ sang step sau) | Chưa đạt thì |
|---|---|---|---|---|---|---|
| 1 | video-script | Đọc bài học, chốt 1 ý chính | L | `lesson.md`; chọn video ngắn / dài; `beginner` (L0) hay `tech` (L1+) | `lesson.md` là `verified`; viết được 1 câu "video này giải quyết vấn đề gì" | bài chưa `verified`: dừng, báo Q |
| 2 | video-script | Chia đoạn bắt buộc | L | theo `docs/video-style.md`: video ngắn: hook → bối cảnh → 2–3 ý bằng hình → cú lật (`mistake` + `react`) → chốt + CTA, ≤ 2 cảnh `code` ≤ 8 dòng, không `terminal`; video dài: cấu trúc đầy đủ | đủ đoạn bắt buộc của định dạng; mỗi đoạn 1 ý | sửa danh sách đoạn |
| 3 | video-script | Viết lời đọc | L | `assets/voice-<fmt>.txt`, một đoạn mỗi cảnh; câu ngắn; không "ví von"; CTA video ngắn: "đầy đủ ở mô tả và bình luận" | đọc to: ngắn 60–120 s (tới 180 s vẫn được, tối đa 5 phút), dài 10–15 phút, tối thiểu 8 (`docs/video-style.md` "Độ dài"); `grep -c YouTube` = 0 với video ngắn | viết lại đoạn quá dài |
| 4 ⛔ | video-script | Q duyệt kịch bản | Q | lead gửi kịch bản + thời lượng ước tính | Q đồng ý | về Step 2 hoặc 3 |
| 5 | video-storyboard | Tạo khung dự án | W | `uv run python -m video_tools.scaffold <track> <slug> <fmt>` (trong `video-engine/tools/`) | có `STORYBOARD.md` + thư mục `<fmt>/` | báo lỗi nguyên văn |
| 6 | video-storyboard | Chọn cảnh cho từng đoạn | L | `video-engine/schema/scene-catalog.json`; 2D trước; `formula` (Manim) chỉ khi có công thức; `scene-3d` (Three.js) chỉ khi 2D không diễn tả được không gian/lớp | mỗi đoạn có đúng 1 cảnh, mọi slot bắt buộc đã điền | chọn lại cảnh |
| 7 | video-storyboard | Lập danh sách tài nguyên cần lấy | L | SFX, icon, minh hoạ, clip Manim: có trong `library/index.json` hoặc ghi `NEW:` kèm nguồn + giấy phép; dựng/tải xong thì thêm vào kho | `uv run python -m video_tools.library check` OK; không còn `NEW:` chưa có nguồn | tìm nguồn khác hoặc vẽ |
| 8 | video-storyboard | Bố cục | L | 9:16 theo hướng dẫn vùng an toàn (mục "Bố cục và cảnh", được phá khi cần); 16:9 dùng `.is-wide` | mỗi cảnh ghi vùng đặt nội dung; chỗ nào phá vùng an toàn thì ghi lý do | sửa bố cục |
| 9 | video-storyboard | Camera, chuyển cảnh, SFX | L | drift mặc định; punch-in khi lời chỉ vào 1 dòng code / 1 node; hoà cảnh 0,4 s + whoosh ở mọi điểm cắt; intro chồng hook; không nhạc nền | cột chuyển cảnh và SFX trong storyboard đã điền cho mọi cảnh | điền nốt |
| 10 | video-storyboard | Kiểm storyboard | W | `uv run python -m video_tools.check_storyboard STORYBOARD.md` | 0 lỗi | về Step 6–9 theo lỗi |
| 11 ⛔ | video-storyboard | Q duyệt storyboard | Q | lead gửi bảng storyboard | Q đồng ý | về step Q chỉ ra (6–9) |
| 12 | video-build | Thu giọng | W | `cd video-engine/voice && uv run python tts.py <txt> <wav> --voice "Hải Đăng"` | có wav; thời lượng trong khoảng của Step 3 | sửa lời (Step 3) nếu quá dài |
| 13 | video-build | Lấy mốc từng từ | W | lưu `assets/transcript.json` cũ; `npx hyperframes transcribe <wav> --model small --language vi`; chữ theo kịch bản, chỉ lấy mốc | số từ khớp kịch bản; file `transcript.json` cũ đã khôi phục nếu bị ghi đè | thu lại giọng (Step 12) nếu đọc sai chữ |
| 14 | video-build | Dựng cảnh + điền biến | W | scene mới: chép từ `scenes/hyperframes/`; scene đã tuỳ chỉnh: `git merge-file`, không chép đè; điền `data-variable-values`, captions; clip Manim/3D vào `assets/` | `check --json` ok (0 lỗi) | khôi phục bản sao lưu, sửa từng scene |
| 15 | video-build | Cắt khoảng lặng | W | `uv run python -m video_tools.retime <project> [--words <json>] --tail 0.8 --last-tail <đủ để dòng cuối hiện ≥ 2 s>` | `silencedetect -45dB d=1` không còn khoảng im ngoài chỗ cố ý; `check` không báo `line_unread` | tăng `--last-tail` / `--tail` |
| 16 | video-build | Hoà cảnh | W | `uv run python -m video_tools.xfade <project>` (chỉ 1 lần) | in "N diem cat hoa canh" với N = số cảnh − 1 (trừ intro) | khôi phục `index.html` trước Step 16 rồi chạy lại |
| 17 | video-build | Kiểm dự án + ảnh khung | W→L | `check --json`; `snapshot --at <mỗi điểm cắt, giữa mỗi cảnh>`; lead xem ảnh | `ok: true`; không cảnh báo `dead_stretch`, `text_box_overflow` (`outside_safe_zone` chỉ ghi chú, không chặn); lead xem ảnh không thấy chồng chữ, khung trống | về Step 14 (cảnh lỗi) hoặc 8 (bố cục) |
| 18 | video-build | Render | W | `npx hyperframes render -o video-engine/out/<group>/L<n>-<level>/<raw>.mp4` | ffprobe: đúng kích thước (1080×1920 / 1920×1080) và thời lượng = root | báo lỗi nguyên văn |
| 19 | video-build | Kiểm khung hình | W | `uv run python -m video_tools.frame_check <raw> --format <fmt>` | in `OK` | về Step 17 |
| 20 | video-build | Chuẩn hoá âm lượng | W | `uv run python -m video_tools.loudness master <raw> <final>`; xoá raw | in `[DAT]` (I −14 ±1 LUFS, TP ≤ −1,5 dBTP) | báo lead (lỗi công cụ, không tự chỉnh tay) |
| 21 | video-build | Phụ đề ngoài (video dài) | W | `uv run python -m video_tools.srt <project>/assets/words-retimed.json <final>.srt`; video dài không có host captions | số cue > 0; cue cuối kết thúc trước hết video | video ngắn: bỏ qua step này |
| 22 ⛔ | video-build | Lead kiểm độc lập rồi Q xem | L→Q | đo lại âm lượng; `silencedetect`; `volumedetect` tại điểm cắt; ảnh khung tại mọi điểm cắt; xem intro; báo Q kèm số liệu | đạt mục "Tiêu chí đạt của một video"; Q duyệt | về step gây lỗi |

## Âm thanh

- Không nhạc nền (BGM). Chỉ giọng đọc và SFX.
- Giọng: VieNeu-TTS, giọng "Hải Đăng". Lời đầu tiên bắt đầu sau ≥ 0,2 s (đệm
  im lặng đầu file giọng bằng `adelay`).
- Khoảng lặng giữa hai câu ≤ 1 s. Mỗi cảnh dài bằng lời đọc của nó + 0,8 s;
  cảnh cuối có thể giữ thêm để đọc kết quả (terminal, CTA).
- SFX: whoosh (0,45 s, volume 0,5) tại mỗi điểm cắt; intro có tiếng gõ phím,
  click và sting đúng mốc trong `intro.html` (`typeAt`, `enterAt`); tối đa 1 SFX
  khác mỗi 4–5 s.
- Master bằng `video_tools.loudness master` trên MP4 đã render: phải in
  `[DAT]` (I −14 ±1 LUFS, TP ≤ −1,5 dBTP; công cụ chừa 1,5 dB cho mã hoá AAC).
- Kiểm độc lập: đo lại bằng `measure_loudness`, `silencedetect` (không có
  khoảng im > 1 s ngoài chỗ cố ý), `volumedetect` tại mỗi điểm cắt (có whoosh).

## Chuyển cảnh

- Không cắt cứng. Mọi điểm cắt sau hook hoà cảnh 0,4 s: cảnh trước kéo dài
  thêm 0,4 s (host và `clip` bên trong), host cảnh sau có `z-index` cao hơn và
  timeline gốc `main` tween `opacity` của host đó 0→1 trong 0,4 s. Lời đọc giữ
  nguyên vị trí.
- Intro (terminal gõ lệnh): nền nằm ở `#intro-bg` và mờ cùng intro; host intro
  bắt đầu 0,2 s trước khi hook hết (hook kéo dài 0,2 s bên dưới), `z-index`
  cao hơn hook; cảnh sau intro hoà vào như mọi điểm cắt khác.
- Thời lượng `clip` trong mỗi scene bằng thời lượng host; lệch thì nội dung
  tắt sớm và để lại khung trống.
- Phụ đề (host `captions`) có `z-index` cao nhất.
- Công cụ: thêm `video_tools.xfade` làm việc trên (kéo dài cảnh trước, fade
  host, chèn whoosh) cho một dự án HyperFrames, có test. Không viết tay lại mỗi
  video.

## Phụ đề

- Video ngắn: phụ đề đốt vào hình (host `captions`, 3–5 từ mỗi trang, từ đang
  đọc màu `c-6`).
- Video dài: không đốt phụ đề. Xuất `.srt` bằng `video_tools.srt` (từ
  `index.html` hoặc words JSON) trước khi bỏ host `captions`; khi dời mốc thời
  gian phải xuất lại `.srt`.

## Camera

- Mặc định mọi scene nội dung trôi chậm (drift) `scale 1 → 1,035` suốt thời
  lượng clip, đọc thời lượng từ chính `data-duration` của clip (retime/xfade đổi
  thời lượng thì không phải sửa lại); không có hai tween trên cùng thuộc tính.
- Punch-in (phóng vào một dòng code hay một node) khi lời đọc chỉ vào chi tiết
  đó: tween `scale`/`x`/`y` trên một wrapper bên trong clip, ease `power2.inOut`
  (`.claude/skills/hyperframes/references/motion.md`); mẫu sẵn:
  `npx hyperframes catalog --tag camera --json`.
- Không để hình đứng yên > 3 s (check báo `dead_stretch`).

## 2D và 3D

- Mặc định 2D trong HyperFrames.
- `formula` (ManimCE, không LaTeX): viết `Text` trong
  `video-engine/clips/manim/<file>.py`, render
  `uv run manim -qh --transparent --format webm <file>.py <Scene>` (WebM VP9 có
  alpha; Chromium không phát alpha của `.mov`), copy vào `assets/`, scene
  `formula` đặt `<video>` ngoài phần tử có hẹn giờ. Mẫu:
  `clips/manim/formula_hash_index.py`.
- `scene-3d` (Three.js nạp từ CDN như GSAP, vẽ theo timeline nên render ổn
  định): scene `scenes/hyperframes/scene-3d/scene-3d.html` dựng từ block
  registry `exploded-stack` (chồng lớp tách ra). Hiện chỉ có 16:9; bản 9:16 làm khi có bài cần (Q, 2026-12-20). Cảnh 3D khác:
  tìm trong registry (`catalog --query "<ý> three.js"`) rồi chỉnh theo kit.

## Bố cục và cảnh

- Vùng an toàn 9:16 (Q chọn 2026-12-20: hướng dẫn, không bắt buộc): nên đặt chữ
  và hình chính trong y 288–1248, x 120–888, dưới y 840 tới x 780 (thanh nút
  TikTok). Được phá khi bố cục cần, vì video còn đăng nơi khác; check báo
  `outside_safe_zone` là cảnh báo mềm, không chặn Step 17. Không bố cục lại
  hàng loạt các scene hiện có; scene mới thì theo hướng dẫn này.
- Chọn cảnh trong `video-engine/schema/scene-catalog.json`; 16:9 dùng bố cục
  `.is-wide` (mỗi scene tự đọc `data-width`/`data-height` của chính nó, root
  scene trong bản copy đặt `1920×1080`).
- Không chép đè scene gốc lên bản trong production đã có tuỳ chỉnh riêng: so
  `git diff` trước, chỉ thêm scene mới hoặc gộp tay.

## Tiêu chí đạt của một video

`check --json` ok; ảnh khung tại mỗi điểm cắt cho thấy hai cảnh chồng mờ; câu
đầu nghe trọn; không khoảng im > 1 s ngoài chỗ cố ý; `[DAT]`; `ffprobe` đúng
kích thước và thời lượng; video dài có `.srt` khớp mốc.

## Tiêu chí chấp nhận

1. Ba thư mục `.claude/skills/video-script/`, `video-storyboard/`,
   `video-build/`, mỗi thư mục có `SKILL.md` với front matter `name` và
   `description` ("Use when…").
2. `video_tools.xfade` có test và qua `unittest`; `video-build` dùng nó.
3. Mỗi lệnh trong skill chạy được ở repo hiện tại.
4. Mỗi skill được thử bằng một subagent áp dụng vào một tình huống mới, và
   làm đúng các mục ở trên mà không cần lead bổ sung.
5. `AGENTS.md` có một dòng trỏ tới ba skill.
6. Mẫu `video-engine/templates/video-plan.md` có bảng 22 step và nhật ký quyết
   định; skill `video-script` tạo `PLAN-<fmt>.md` từ mẫu ở Step 1, mọi skill cập
   nhật trạng thái step theo "Luật cập nhật".

## Quyết định chờ Q

1. ~~Vùng an toàn 9:16~~ — Q chọn (a) làm hướng dẫn, được phá (2026-12-20).
2. ~~`scene-3d` cho 9:16~~ — Q chọn: làm khi có bài cần (2026-12-20); tới lúc đó skill `video-storyboard` báo `scene-3d` chỉ dùng cho video dài.

## Ngoài phạm vi

- Không thêm engine mới (OpenMontage: Q không dùng).
- Không làm skill cho đăng video, thumbnail, hay tin tức.
- Không sửa ba video mẫu.
