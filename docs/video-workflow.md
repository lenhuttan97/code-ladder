# Quy trình làm một video

Áp dụng cho một bài học. Mỗi bài cho ra hai video: YouTube (5–15 phút, 15 là mức trung bình, không ngắn hơn 5 phút, 1920×1080)
và TikTok hay video dọc (hơn 1 phút, tối đa 5 phút, 1080×1920, câu mồi trong 3 giây đầu). Hai video làm theo
cùng các bước dưới đây.

Phong cách (độ dài, tiêu đề, cấu trúc, hình ảnh): `docs/video-style.md`.

Mọi thứ chạy local trên CPU. Công cụ đã cài được ghi trong `AGENTS.md`, mục
"Installed tools".

## Tóm tắt

| Bước | Việc | Ai làm | Kết quả | Trạng thái bài |
|---|---|---|---|---|
| 0 | Bài học đã kiểm chứng | agent | `lesson.md`, `code/` chạy được, test pass | `verified` |
| 1 | Viết kịch bản | agent, Q duyệt | `video/youtube.md`, `video/tiktok.md` | `scripted` |
| 2 | Thu giọng đọc | agent | `video/assets/voice-<format>.wav` | |
| 3 | Làm phụ đề | agent, Q soát | transcript có mốc thời gian từng từ | |
| 4 | Dựng cảnh | agent | project HyperFrames trong `video/<format>/` | |
| 5 | Kiểm tra | agent | `check` không còn lỗi, ảnh snapshot | |
| 6 | Xem trước | Q duyệt | link preview | |
| 7 | Render | agent | `video-engine/out/<track>-<nnn>-<format>.mp4` | `recorded` |
| 8 | Đăng | Q | link video trong `lesson.md` | `published` |

`<format>` là `youtube` hoặc `tiktok`. Thư mục bài học:
`tracks/<track>/L<n>-<level>/<nnn>-<slug>/`.

Thư mục chạy lệnh: bước 2 chạy trong `voice/`; bước 3 chạy trong thư mục bài
học; bước 4 chạy `init` trong thư mục bài học; bước 5–7 chạy trong
`video/<format>/` của bài.

## 0. Điều kiện bắt đầu

- `status: verified` trong front matter của `lesson.md`: mọi ví dụ trong `code/`
  chạy được và test pass.
- Video `tech` có cảnh so sánh giữa các ngôn ngữ thì `code/` có
  `code/java/`, `code/python/`, `code/nodejs/`, mỗi thư mục chạy được và có
  test.
- Chỉ làm video từ `lesson.md`. Thấy sai trong lúc làm video thì sửa
  `lesson.md` trước, rồi làm lại kịch bản.

## 1. Viết kịch bản

Sinh `video/youtube.md` và `video/tiktok.md` từ `lesson.md`, theo
`docs/video-style.md`:

1. Xác định loại video theo `level` của bài: L0 là `beginner`, L1–L4 là
   `tech`.
2. Đặt tiêu đề theo các mẫu trong `docs/video-style.md`.
3. Theo cấu trúc: Mồi → Hứa → Giải thích → Code (chỉ `tech`) → Lỗi hay gặp →
   Chốt.
4. Kiểm danh sách phần bắt buộc:
   - `tech`: sơ đồ động cho mọi khái niệm trừu tượng; ví dụ code cụ thể có
     kết quả chạy; ít nhất một cảnh so sánh
     "X và Y"; cảnh so sánh Java/Python/Node.js khi chủ đề có ở nhiều track.
   - `beginner`: so sánh đời thường cho mỗi khái niệm; giải nghĩa mọi thuật
     ngữ; một cảnh "trong thực tế" có nguồn.

Chia kịch bản theo cảnh, mỗi cảnh ghi:

- **Lời đọc:** câu sẽ đưa vào TTS. Viết thuần tiếng Việt, câu ngắn. Thuật ngữ
  tiếng Anh giữ nguyên (`class`, `async`), không phiên âm.
- **Hình:** cái hiện trên màn hình (code, sơ đồ, chữ nhấn mạnh). Code lấy từ
  `code/`, không viết code mới trong video.
- **Thời lượng ước tính.**

TikTok là bản tóm tắt của cả bài: lướt qua các ý chính theo đúng thứ tự của `lesson.md`, mỗi ý vài câu. 3 giây đầu là câu mồi: một câu hỏi hoặc một
lỗi hay gặp.

Q duyệt kịch bản, rồi đổi `status: scripted`.

## 2. Thu giọng đọc (VieNeu-TTS)

Gộp phần "Lời đọc" của mọi cảnh vào `video/assets/voice-<format>.txt`, rồi chạy
script `voice/tts.py` từ `voice/`:

```sh
cd voice
uv run python tts.py --list-voices
uv run python tts.py ../tracks/<track>/L<n>-<level>/<nnn>-<slug>/video/assets/voice-youtube.txt \
  ../tracks/<track>/L<n>-<level>/<nnn>-<slug>/video/assets/voice-youtube.wav
```

- Giọng mặc định: **Hải Đăng** (nam, Bắc, tự nhiên). Có 25 giọng mẫu; đổi bằng
  `--voice "<tên>"`.
- `--temperature`: dùng **0.8** (mặc định) cho toàn bộ lời đọc. Hai mức khác
  để dành, xem mục "Quyết định giọng đọc" bên dưới.
- Viết lời đọc theo kiểu văn nói, vì dấu câu quyết định chỗ nghỉ: dòng trống
  nghỉ 0.70 s, hết câu 0.50 s, dấu phẩy 0.30 s.
  - Câu ngắn, mỗi câu một ý. Thêm dấu phẩy ở chỗ người thật sẽ ngừng.
  - Nói với người xem: "các bạn", "mình".
  - Đọc code thành chữ: `System.out.println` viết thành "System chấm out chấm
    println"; `Hello.java` thành "Hello chấm java".
  - Ví dụ:

    ```text
    Xin chào các bạn, mình là code ladder.
    Hôm nay, mình cùng các bạn học bài đầu tiên của track Java. Đó là chương trình Hello World.

    Mọi chương trình Java, đều bắt đầu từ hàm main. Trong hàm main, ta gọi System chấm out chấm println, để in một dòng chữ ra màn hình.
    ```
- Văn bản dài được tự cắt thành đoạn 256 ký tự.
- Đo trên máy này: 375 ký tự cho ra 22.7 giây audio, mất 16.4 giây, dùng tối đa
  khoảng 1.5 GB RAM. Lần chạy đầu tải model (khoảng 581 MB) vào
  `~/.cache/huggingface`.
- Nghe lại. Đọc sai thuật ngữ thì sửa cách viết trong file `.txt` rồi chạy lại.
- File `.wav` không vào git (`.gitignore`). Chỉ commit file `.txt`.

### Quyết định giọng đọc (2026-12-13)

Q đã nghe so sánh 7 giọng và 3 mức temperature, rồi chọn:

| Mức | Dùng khi | Trạng thái |
|---|---|---|
| **0.8**, văn nói, Hải Đăng | toàn bộ lời đọc, mặc định | đang dùng |
| 0.95 | đoạn cần nhấn mạnh (câu mồi, cảnh báo lỗi hay gặp, kết luận) | để dành. Đọc có hồn hơn nhưng **đọc sai một số từ**: phải sửa trước khi dùng (ví dụ bằng `phoneme_dict` của VieNeu, hoặc viết lại từ đó) |
| 0.65 | một số đoạn hợp với giọng đều, phẳng; chọn đoạn cụ thể khi làm video thật | để dành |

Trộn nhiều mức trong một video: tách đoạn đó ra file `.txt` riêng, chạy
`tts.py` với `--temperature` tương ứng, rồi đặt từng file `.wav` thành một
`<audio>` riêng trong HyperFrames.

## 3. Làm phụ đề

```sh
npx hyperframes transcribe video/assets/voice-youtube.wav --model small --language vi
```

- Bắt buộc ghi `--model small --language vi`. Model mặc định `small.en` sẽ dịch
  tiếng Việt sang tiếng Anh mà không báo.
- Cần `whisper.cpp` (`sudo apt install whisper.cpp`).
- So transcript với kịch bản: sửa tên thuật ngữ, tên hàm bị nhận sai. Kịch bản
  là bản đúng.
- Cách hiện phụ đề trong video: đọc `.claude/skills/hyperframes/references/captions.md`.

## 4. Dựng cảnh (HyperFrames)

Agent làm theo skill `/hyperframes`. Tạo project trong thư mục bài học:

```sh
npx hyperframes init video/youtube --skip-skills
```

- Mỗi cảnh của kịch bản là một sub-composition trong `compositions/`.
- Đặt voice-over là một `<audio>` có `id` trong composition gốc. Độ dài video
  (`data-duration`) bằng độ dài file voice.
- Tìm hiệu ứng, chuyển cảnh, kiểu phụ đề trong registry (`/hyperframes-registry`)
  trước khi tự viết.
- Cảnh dùng lại cho nhiều bài thì đặt trong `video-engine/scenes/`.
- Cảnh 3D chỉ khi `scene3d` trong `lesson.md` khác `null`. Cảnh đó phải vẽ
  được từ một thời điểm `t` bất kỳ (tua được), không chạy vòng
  `requestAnimationFrame` tự do.

## 5. Kiểm tra

```sh
npx hyperframes lint
npx hyperframes check --json
npx hyperframes snapshot
```

- Sửa hết lỗi của `check`, rồi mới chạy tiếp.
- Mở ảnh trong `.hyperframes/artifacts/snapshots/` và xem từng cảnh: code đọc
  được không, chữ có tràn khung không, phụ đề có khớp lời không.

## 6. Xem trước

```sh
npx hyperframes preview --background
```

Gửi link cho Q. Q xem, góp ý, agent sửa và kiểm tra lại (bước 5). Chỉ render
khi Q duyệt.

## 7. Render

```sh
OUT="$(git rev-parse --show-toplevel)/video-engine/out"
npx hyperframes render --quality draft -o "$OUT/<track>-<nnn>-youtube.mp4"
npx hyperframes render --quality delivery -o "$OUT/<track>-<nnn>-youtube.mp4"
```

- Dùng `draft` khi đang chỉnh, `delivery` cho bản cuối.
- Lần render đầu tiên tải `chrome-headless-shell`.
- Kiểm tra file: `ffprobe` phải báo đúng thời lượng và kích thước (1920×1080
  hoặc 1080×1920).
- `video-engine/out/` và `*.mp4` không vào git.
- Render xong cả hai bản thì đổi `status: recorded`.

## 8. Đăng

Q đăng video. Sau đó ghi link vào front matter của `lesson.md`:

```yaml
video:
  youtube: https://...
  tiktok: https://...
```

Rồi đổi `status: published`.

## Giao cho worker

Lead (Claude Code) có thể giao từng bước cho worker (OpenCode) qua `hc`. Ví dụ:
một worker thu giọng (bước 2) trong lúc worker kia dựng cảnh (bước 4). Mỗi
worker chỉ làm một video của một bài. Báo cáo về bằng `hc send`.
