# Quy trình làm một video

Áp dụng cho một bài học. Mỗi bài cho ra hai video: video dài, đăng YouTube (5–15 phút, 15 là mức trung bình, không ngắn hơn 5 phút, 1920×1080) và video ngắn, khổ dọc, đăng TikTok / Shorts (hơn 1 phút, tối đa 5 phút, 1080×1920, câu mồi trong 3 giây đầu; chốt bằng "bản đầy đủ trong mô tả và bình luận", không nhắc YouTube). Tên định dạng trong lệnh và thư mục vẫn là `youtube` / `tiktok`. Hai video làm theo cùng các bước dưới đây; có thể làm chỉ một định dạng (xem mục (h) bên dưới).

Phong cách (độ dài, tiêu đề, cấu trúc, hình ảnh): `docs/video-style.md`.

Mọi thứ chạy local trên CPU. Công cụ đã cài được ghi trong `AGENTS.md`, mục "Installed tools".


> Quy trình chính thức (22 step, luật chuyển bước, PLAN theo video) nằm ở
> `docs/specs/2026-12-19-video-skills.md` và ba skill `video-script`,
> `video-storyboard`, `video-build`. Khi file này khác với spec, spec đúng.

> Cách nhanh (từ 2026-12-23): khi mọi cảnh đã viết trong `STORYBOARD-<fmt>.md`,
> `video_tools.build_project` làm bước 5–7 và cắt khoảng lặng, sau đó chạy
> `video_tools.xfade` một lần. Xem skill `video-build`, "Fast path".

## Tóm tắt

| Bước | Việc | Lệnh (chạy trong `video-engine/tools/` trừ khi ghi khác) | Kết quả | Trạng thái bài |
|---|---|---|---|---|
| 0 | Bài học đã kiểm chứng | — | `lesson.md`, `code/` chạy được, test pass | `verified` |
| 1 | Tạo khung video (scaffold) | `uv run python -m video_tools.scaffold <track> <slug> <fmt>` (ví dụ `java/core 000-what-is-java tiktok`) | `STORYBOARD-<fmt>.md` + `<fmt>/` dự án HyperFrames | `verified` (giữ) |
| 1b | Viết STORYBOARD-<fmt>.md + danh sách cần dựng | đọt tay `STORYBOARD-<fmt>.md` (mẫu `video-engine/templates/storyboard.md`); điền ô, SFX, chuyển cảnh, `NEW:` cho tài sản chưa dựng | `STORYBOARD-<fmt>.md` đã điền | `verified` |
| 2 | Kiểm tra storyboard | `uv run python -m video_tools.check_storyboard STORYBOARD-<fmt>.md [--final] [--voice <giọng>.wav]` | báo lỗi/cảnh báo (id không có trong kho, `NEW:` chưa dựng, `monetized_ok: false`, giọng vs storyboard chênh lệch > 10%) | `verified` |
| 3 | Q duyệt storyboard | Q xem bảng storyboard trên giấy trước khi thu giọng | duyệt hoặc yêu cầu sửa | `scripted` |
| 4 | Dựng tài sản vào kho | thêm file vào `video-engine/library/` theo `index.json`, đọc giấy phép nguồn, ghi `last_verified` | mục lục `index.json` cập nhật | `scripted` |
|  | Kiểm tra kho tài sản | `uv run python -m video_tools.library check` | `OK: N tài sản, không lỗi` | `scripted` |
| 5 | Thu giọng đọc (VieNeu-TTS) | `cd video-engine/voice && uv run python tts.py ../productions/<track>/<slug>/assets/voice-tiktok.txt ../productions/<track>/<slug>/assets/voice-tiktok.wav --voice "Hải Đăng"` | `assets/voice-tiktok.wav` (lưu cạnh `assets/voice-tiktok.txt` trong production) | `scripted` |
| 6 | Làm phụ đề | `npx hyperframes transcribe ../assets/voice-tiktok.wav --model small --language vi` (chạy trong `<format>/` của production) | transcript có mốc thời gian từng từ | `scripted` |
| 7 | Điền biến vào cảnh | điền `data-variable-values` của mỗi scene từ transcript + slots trong `STORYBOARD-<fmt>.md` | dự án `<format>/` sẵn sàng render | `scripted` |
| 8 | Render bản thảo | `npx hyperframes render --quality draft -o "$(git rev-parse --show-toplevel)/video-engine/out/<group>/L<n>-<level>/<group>-<track>-<nnn>-<slug>-<format>-draft.mp4"` | file MP4 draft | `scripted` |
| 9 | Kiểm tra khung hình | `uv run python -m video_tools.frame_check <draft.mp4> --format <format>` | không có khung trống, frame 0 không trống, coverage hình chính ≥ 0.60, không đứng yên quá lâu | `scripted` |
| 10 | Master âm lượng | `uv run python -m video_tools.loudness master <voice-mix.wav> <voice-mix-mastered.wav>` | `I ≈ -14 LUFS ± 1`, `TP ≤ -1.5 dBTP`; file mastered thay file giọng trộn trong project | `scripted` |
| 11 | Xem trước | `npx hyperframes preview --background` (chạy trong `<format>/`) | link preview, Q duyệt | `scripted` |
| 12 | Render chính thức | `npx hyperframes render --quality delivery -o "$(git rev-parse --show-toplevel)/video-engine/out/<group>/L<n>-<level>/<group>-<track>-<nnn>-<slug>-<format>.mp4"` | file MP4, `ffprobe` đúng thời lượng và kích thước (1920×1080 hoặc 1080×1920) | `recorded` |
| 13 | Đăng | Q đăng, ghi link vào front matter `lesson.md` (`video:`) | link video | `published` |

`<track>` là tên đầy đủ `<nhóm>/<track>` (ví dụ `java/core`, `database/postgresql`); trong tên file render, `/` đổi thành `-` (`java-core-000-tiktok.mp4`). `<format>` là `youtube` hoặc `tiktok`. `<nnn>` là số bài học theo roadmap (ví dụ `000`). Thư mục bài học: `tracks/<track>/L<n>-<level>/<nnn>-<slug>/`. Thư mục production: `video-engine/productions/<track>/<nnn>-<slug>/`.

### (h) Làm chỉ một định dạng
Nếu chỉ làm TikTok (hoặc chỉ YouTube), hãy chạy các bước cho định dạng đó mà bỏ qua định dạng kia. `status` đổi thành `recorded` sau khi bản render chính thức của định dạng đang làm xong (bước 12); đổi `published` sau khi Q đăng (bước 13). Không cần đợi định dạng khác nếu không làm.

## 0. Điều kiện bắt đầu

- `status: verified` trong front matter của `lesson.md`: mọi ví dụ trong `code/` chạy được và test pass.
- Video `tech` có cảnh so sánh giữa các ngôn ngữ thì `code/` có `code/java/`, `code/python/`, `code/nodejs/`, mỗi thư mục chạy được và có test.
- Chỉ làm video từ `lesson.md`. Thấy sai trong lúc làm video thì sửa `lesson.md` trước, rồi làm lại kịch bản.

## 1. Tạo khung video (scaffold)

Từ thư mục `video-engine/tools/`:

```sh
uv run python -m video_tools.scaffold <track> <slug> <fmt>
```

Ví dụ:

```sh
uv run python -m video_tools.scaffold java 000-what-is-java tiktok
```

Lệnh này:
- Tạo `video-engine/productions/<track>/<slug>/STORYBOARD-<fmt>.md` từ mẫu `video-engine/templates/storyboard.md`, điền đường dẫn `lesson` nếu `tracks/<track>/L<...>/<slug>/lesson.md` tồn tại (ngược lại báo lỗi).
- Tạo `<fmt>/` là dự án HyperFrames chạy được: `index.html` (kích thước theo fmt: tiktok 1080×1920, youtube 1920×1080), `hyperframes.json`, `package.json`, `meta.json`, `transitions.js`, `kit.css`, thư mục `_kit`, mọi thư mục cảnh trong `video-engine/scenes/hyperframes/` (trừ `_kit` và `gallery`), font vào `assets/fonts/`.
- Báo lỗi nếu thư mục đã tồn tại, định dạng không hỗ trợ, hoặc không tìm thấy `lesson.md`.

Scaffold chỉ tạo khung; `status` vẫn là `verified`. Chỉ đổi thành `scripted` sau bước 3 (Q duyệt storyboard).

## 1b. Viết STORYBOARD-<fmt>.md + danh sách cần dựng

Điền `STORYBOARD-<fmt>.md` theo mẫu: frontmatter (`format`, `lesson`, `level`, `catalog_version: 1`), mỗi cảnh là `## Scene N — Title` với `type`, `duration`, `transition_in`, `voiceover`, `slots` (JSON), `beats`, `sound` (danh sách cue `id @ offset` hoặc `id @ "từ neo"`). Cuối bảng là **Danh sách cần dựng** = mọi `NEW:`. Dựng xong thì vào kho, thay `NEW:` bằng id thực.

## 2. Kiểm tra storyboard

```sh
uv run python -m video_tools.check_storyboard STORYBOARD-<fmt>.md [--final] [--voice <giọng>.wav]
```

- `--final`: đánh dấu `NEW:` chưa dựng thành lỗi (mặc định chỉ cảnh báo). Dùng khi tất cả `NEW:` đã được dựng vào kho và đang chuẩn bị render.
- `--voice`: đường dẫn file WAV giọng đọc (lưu ở `video-engine/productions/<track>/<slug>/assets/voice-<format>.wav`); nếu tổng thời lượng storyboard chênh lệch so với giọng đọc quá 10% thì báo cảnh báo `voice_length_mismatch`.

Sửa hết lỗi (error) trước khi tiếp tục. Cảnh báo (warning) được giữ nếu Q chấp nhận.

## 3. Q duyệt storyboard

Q xem bảng storyboard trên giấy trước khi thu giọng, thấy ngay danh sách cần dựng của bài. Chỉ sau đó mới sang bước thu giọng và dựng cảnh. Khi Q duyệt, đổi `status: scripted`.

## 4. Dựng tài sản vào kho + kiểm tra kho

Mọi tài nguyên dùng trong storyboard (SFX, BGM, icon, …) phải có mục trong `video-engine/library/index.json` và giấy phép đã đọc từ trang nguồn (`last_verified`). Thêm file vào `video-engine/library/`, cập nhật `index.json`. Không sửa đè file đã có; thay bản mới thì tăng `v`.

```sh
uv run python -m video_tools.library check
```

Phải ra `OK: N tài sản, không lỗi` trước khi dùng tài sản trong storyboard (`--final`).

(Lần kiểm tra này là duy nhất; không lặp lại sau này trừ khi tài sản thay đổi.)

## 5. Thu giọng đọc (VieNeu-TTS)

Gộp phần "Lời đọc" của mọi cảnh vào `video-engine/productions/<track>/<slug>/assets/voice-<format>.txt`, rồi chạy từ `video-engine/voice/`:

```sh
cd video-engine/voice
uv run python tts.py ../productions/<track>/<slug>/assets/voice-tiktok.txt \
  ../productions/<track>/<slug>/assets/voice-tiktok.wav --voice "Hải Đăng"
```

- Giọng mặc định: **Hải Đăng** (nam, Bắc, tự nhiên). Đổi bằng `--voice "<tên>"`.
- `--temperature`: dùng **0.8** (mặc định).
- File `.wav` không vào git (`.gitignore`). Chỉ commit file `.txt`.
- File `voice-<format>.wav` và `voice-<format>.txt` nằm cùng thư mục `assets/` của production (cạnh nhau), không nằm trong thư mục `<format>/` HyperFrames.

## 6. Làm phụ đề

Chạy trong thư mục `<format>/` của production (ví dụ `video-engine/productions/<track>/<slug>/tiktok/`):

```sh
npx hyperframes transcribe ../assets/voice-tiktok.wav --model small --language vi
```

- Bắt buộc ghi `--model small --language vi`.
- So transcript với kịch bản: sửa tên thuật ngữ, tên hàm bị nhận sai. Kịch bản là bản đúng.
- Video dài: không đốt phụ đề. Sau khi điền captions (bước 7), xuất `.srt` rồi bỏ host `captions` khỏi `index.html`:
  `uv run python -m video_tools.srt <production>/youtube/index.html ../out/<group>/L<n>-<level>/<group>-<track>-<nnn>-<slug>-youtube.srt` (chạy trong `video-engine/tools/`).

## 7. Điền biến vào cảnh

Điền `data-variable-values` của mỗi sub-composition từ transcript (mốc từng từ) và các slot trong `STORYBOARD-<fmt>.md`. Phụ đề lấy chữ từ kịch bản, chỉ lấy mốc thời gian từ transcript.

Bước 7 phụ thuộc vào bước 6 (cần transcript), không chạy song song với bước 6.

## 8. Render bản thảo

Trong thư mục `<format>/` của production:

```sh
OUT="$(git rev-parse --show-toplevel)/video-engine/out"
npx hyperframes render --quality draft -o "$OUT/<group>-<track>-<nnn>-<format>-draft.mp4"
```

## 9. Kiểm tra khung hình

```sh
uv run python -m video_tools.frame_check "$OUT/<group>-<track>-<nnn>-<format>-draft.mp4" --format <format>
```

- `frame_check` hỗ trợ `--format tiktok` (khổ dọc, max_still_s = 3) và `--format youtube` (khổ ngang, max_still_s = 4).
- Không có khung trống, frame 0 không trống, coverage hình chính ≥ 0.60, không đứng yên quá lâu.

## 10. Master âm lượng

```sh
uv run python -m video_tools.loudness master <voice-mix.wav> <voice-mix-mastered.wav>
```

- `<in.wav>` là file âm thanh cuối cùng đã trộn (giọng + SFX, không nhạc nền, xuất từ dự án HyperFrames); `<out.wav>` là file đã master, dùng để thay thế file đầu vào trong lane âm thanh của project.
- Kết quả: `I ≈ -14 LUFS ± 1`, `TP ≤ -1.5 dBTP`. Ngoài ngưỡng thì thoát mã 1.

## 11. Xem trước

```sh
npx hyperframes preview --background
```

Chạy trong thư mục `<format>/` của production. Gửi link cho Q. Q xem, góp ý, agent sửa và kiểm tra lại (bước 4–9). Chỉ render khi Q duyệt.

## 12. Render chính thức

Trong thư mục `<format>/` của production:

```sh
OUT="$(git rev-parse --show-toplevel)/video-engine/out"
npx hyperframes render --quality delivery -o "$OUT/<group>-<track>-<nnn>-<format>.mp4"
```

- Dùng `draft` khi đang chỉnh (bước 8), `delivery` cho bản cuối (bước 12).
- Kiểm tra file: `ffprobe` phải báo đúng thời lượng và kích thước (1920×1080 hoặc 1080×1920).
- Bản render nằm trong `video-engine/out/<group>/L<n>-<level>/` (tên cấp giống
  thư mục trong `tracks/`, ví dụ `out/llm/L0-beginner/`); tạo thư mục trước bằng
  `mkdir -p`. Bản mẫu, bản thử để trong `video-engine/out/demo/`. Không để file
  ngay trong `out/`.
- `video-engine/out/` và `*.mp4` không vào git.

## 13. Đăng

Q đăng video. Sau đó ghi link vào front matter của `lesson.md`:

```yaml
video:
  youtube: https://...
  tiktok: https://...
```

Rồi đổi `status: published`.

## Giao cho worker

Lead (Claude Code) có thể giao từng bước cho worker (OpenCode) qua `hc`. Ví dụ: một worker thu giọng (bước 5) trong khi worker khác dựng tài sản vào kho (bước 4) — hai bước này độc lập. Nhưng bước 7 (điền biến vào cảnh) phụ thuộc vào bước 6 (làm phụ đề), không được chạy song song với bước 6. Mỗi worker chỉ làm một video của một bài. Báo cáo về bằng `hc send`.
