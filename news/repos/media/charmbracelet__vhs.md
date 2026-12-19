# charmbracelet/vhs

- Link: https://github.com/charmbracelet/vhs
- Nhóm: media · Ngôn ngữ: Go · License: MIT
- Sao: 21,662 lúc 2026-12-14 · Release / commit mới nhất: v2.0.0 (2026-12-04)
- Đọc ngày: 2026-12-14

## Là gì
VHS "quay" terminal bằng code: viết một file `.tape` liệt kê phím gõ, chờ, cài đặt, rồi `vhs demo.tape` xuất GIF, MP4 hoặc WebM. Mục đích gốc là demo và test tích hợp cho công cụ CLI. (Nguồn: README repo)

## Vấn đề nó giải quyết
Quay màn hình terminal bằng tay: gõ sai, tốc độ không đều, đổi font hay theme phải quay lại từ đầu. Với video lập trình, mỗi lần sửa code ví dụ lại phải quay lại. VHS biến cảnh quay thành file text: sửa một dòng, render lại.

## Cách hoạt động
- `.tape` là chuỗi lệnh: `Output`, `Set` (FontSize, Width, Height, Theme, TypingSpeed, Framerate, PlaybackSpeed, Padding, WindowBar), `Type`, `Enter`, `Sleep`, `Wait /regex/`, `Hide`/`Show`, `Screenshot`, `Require`, `Env`, `Source`.
- VHS chạy một terminal ảo, gõ theo kịch bản, chụp frame, rồi dùng FFmpeg ghép thành file đích.
- `Wait /regex/` chờ output thật (ví dụ test xong) thay vì `Sleep` đoán giờ.
- `Hide` … `Show` chạy lệnh chuẩn bị (cd, cài) mà không lên hình.
- `vhs record > cassette.tape` ghi lại thao tác thật thành tape để sửa.

```mermaid
flowchart LR
  T[demo.tape] --> V[VHS: terminal ảo]
  V -->|"Type / Enter / Wait"| SH[shell chạy code thật]
  SH --> V
  V --> FR[frame]
  FR --> FF[FFmpeg]
  FF --> O[demo.mp4 / .webm / .gif]
```

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Debian/Ubuntu: thêm repo `repo.charm.sh/apt`, rồi `sudo apt install vhs ffmpeg`.
- Hoặc `go install github.com/charmbracelet/vhs@latest`, hoặc Docker: `docker run --rm -v $PWD:/vhs ghcr.io/charmbracelet/vhs <cassette>.tape`.
Cần `ffmpeg` trên PATH (đã có ở máy này). Chạy thuần CPU.

## Ví dụ cụ thể
Từ README:
```tape
Output demo.gif
Set FontSize 46
Set Width 1200
Set Height 600
Type "echo 'Welcome to VHS!'"
Sleep 500ms
Enter
Sleep 5s
```
Gợi ý cho code-ladder (chưa chạy thử): `Output demo.mp4`, `Set Width 1920`, `Set Height 1080`, `Set Theme` theo màu brand, `Type "uv run pytest -q"`, `Enter`, `Wait /passed/`.

## So sánh
| VHS | asciinema + agg | Quay màn hình (OBS) |
|---|---|---|
| Kịch bản `.tape`, render lại được | Ghi thao tác thật, phát lại | Quay tay |
| MP4, WebM, GIF | `.cast`, GIF (qua agg) | Mọi thứ trên màn hình |
| Chạy code thật trong lúc render | Phát lại output đã ghi | Thật nhưng khó lặp lại |

Dùng VHS cho mọi đoạn "chạy code thật" trong video `tech`: lệnh build, test pass, output chương trình. Dùng OBS chỉ khi cần quay IDE hoặc trình duyệt.

## Hạn chế và rủi ro
- Chỉ quay terminal, không quay IDE hay trình duyệt.
- `vhs publish` đẩy GIF lên máy chủ `vhs.charm.sh`: công khai, đừng dùng với nội dung chưa duyệt.
- `vhs serve` mở SSH server với quyền chạy lệnh trên máy host: không bật nếu không cần.
- Thêm repo apt bên thứ ba cần Q duyệt (`AGENTS.md`).

## Dùng được cho code-ladder?
Có, rất hợp: `docs/video-style.md` đòi video `tech` có "code thật". Mỗi bài có thể giữ `video/assets/<name>.tape` cạnh `code/`; sửa ví dụ thì render lại clip, clip MP4 chèn vào scene HyperFrames. Đúng tinh thần "`lesson.md` và `code/` là nguồn, video là dẫn xuất".

## Ý tưởng video
- Loại: tech · Level: L1 · Track: none · Độ dài ước tính: 6 phút
- Tiêu đề: "Quay terminal bằng code: demo không bao giờ gõ sai"
- Dàn ý:
  - Mồi: demo live gõ sai lệnh trước 1.000 người xem.
  - Hứa: viết demo như viết test.
  - Giải thích với sơ đồ động: tape → terminal ảo → frame → FFmpeg.
  - Code/demo: tape chạy `pytest`, `Wait /passed/`, xuất MP4.
  - So sánh: VHS vs asciinema vs OBS.
  - Lỗi hay gặp: dùng `Sleep` thay `Wait`, quên `Hide` khi cài đặt.
  - Chốt: demo là code, sửa một dòng là xong.
- Sơ đồ động cần vẽ: luồng tape → render.

## Nguồn
- https://github.com/charmbracelet/vhs (README)
