# 3b1b/manim

- Link: https://github.com/3b1b/manim
- Nhóm: media · Ngôn ngữ: Python · License: MIT
- Sao: 97,733 lúc 2026-12-14 · Release / commit mới nhất: v1.7.2 (2024-12-13); commit 2026-09-09
- Đọc ngày: 2026-12-14

## Là gì
Manim là engine animation bằng code, làm ra để dựng video giải thích toán của kênh 3Blue1Brown. Mỗi cảnh là một class Python, mỗi bước là một lệnh `self.play(...)`. Thế mạnh: công thức LaTeX là đối tượng có thể biến hình từng ký hiệu sang công thức khác. Repo này là bản **ManimGL** (gói pip `manimgl`) do Grant Sanderson tự duy trì. Từ 2020 có bản fork cộng đồng **ManimCE** (`ManimCommunity/manim`, gói `manim`), ổn định hơn và có tài liệu tốt hơn. (Nguồn: README hai repo)

## Vấn đề nó giải quyết
Vẽ công thức và đồ thị bằng phần mềm dựng phim (After Effects) thì không chính xác, khó sửa, không lặp lại được. Manim tính hình bằng toán, nên đồ thị đúng tỉ lệ và sửa một số là render lại cả cảnh.

## Cách hoạt động
- `Scene.construct()` chứa kịch bản. `Mobject` là mọi thứ vẽ được (hình, chữ, trục, công thức).
- `Tex` / `MathTex` gọi LaTeX ngoài máy để dịch công thức ra SVG, rồi chia SVG thành từng ký hiệu thành `Mobject`.
- Animation (`Write`, `Transform`, `TransformMatchingTex`, `FadeIn`) nội suy giữa hai trạng thái.
- ManimGL vẽ bằng OpenGL, có cửa sổ xem trực tiếp; ManimCE mặc định vẽ bằng Cairo (CPU), có renderer OpenGL tùy chọn.
- FFmpeg ghép frame thành video.

```mermaid
flowchart LR
  P[scene.py] --> T["MathTex(r'a^2+b^2=c^2')"]
  T -->|LaTeX + dvisvgm| S[SVG]
  S --> M[Mobject từng ký hiệu]
  M --> A["self.play(TransformMatchingTex)"]
  A --> R[renderer OpenGL / Cairo]
  R --> F[FFmpeg MP4]
```

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- ManimGL: `pip install manimgl`; Linux cần `ffmpeg`, `libpango1.0-dev`; LaTeX tùy chọn: `sudo apt install texlive-science texlive-fonts-extra texlive-latex-extra`.
- ManimCE: theo https://docs.manim.community/en/stable/installation.html; có image Docker `manimcommunity/manim`.
Python 3.10+. Máy không GPU rời: ManimCE với Cairo chạy thuần CPU; ManimGL cần OpenGL, chạy được bằng GPU tích hợp hoặc Mesa (chưa xác minh trên máy này). Gói TeX Live nặng vài trăm MB tới vài GB.

## Ví dụ cụ thể
Từ README ManimCE:
```python
from manim import *
class SquareToCircle(Scene):
    def construct(self):
        circle = Circle()
        square = Square()
        square.flip(RIGHT)
        square.rotate(-3 * TAU / 8)
        circle.set_fill(PINK, opacity=0.5)
        self.play(Create(square))
        self.play(Transform(square, circle))
        self.play(FadeOut(square))
```
Chạy `manim -p -ql example.py SquareToCircle` (`-ql` chất lượng thấp, render nhanh). Output: MP4 hình vuông biến thành hình tròn.

## So sánh
| ManimGL (3b1b) | ManimCE | Motion Canvas |
|---|---|---|
| Bản gốc, cập nhật theo nhu cầu của 3b1b | Cộng đồng, có test, tài liệu đầy đủ | TypeScript, editor xem trước |
| OpenGL, xem trực tiếp | Cairo (CPU) mặc định | Canvas trong trình duyệt |
| Có kho cảnh thật: `3b1b/videos` | Gallery ví dụ chính thức | `Latex` node dùng MathJax |

Dùng ManimCE cho code-ladder (chạy CPU, tài liệu tốt). Dùng ManimGL khi muốn đọc và học lại cảnh thật trong `3b1b/videos`. Hai bản **không** tương thích API: README cảnh báo không trộn lệnh cài.

## Hạn chế và rủi ro
- Hai phiên bản, cùng tên `manim`: dễ cài nhầm, ví dụ trên mạng lẫn lộn.
- ManimCE đang refactor lớn, tạm không nhận tính năng mới (README).
- Cần TeX Live cho công thức: nặng; lỗi LaTeX khó đọc.
- Render chất lượng cao trên CPU chậm; nên render nháp `-ql`, bản cuối `-qh`.
- Manim ra video riêng, không seek trong HyperFrames được: phải render thành clip rồi chèn vào scene.

## Dùng được cho code-ladder?
Có, cho phần **công thức toán và đồ thị** trong video: attention và softmax (track `llm`), Big-O và độ phức tạp, hash (track `java`, `python`), xác suất. Cách ghép: render clip Manim nền trong suốt (`--transparent`, chưa xác minh với ManimGL) → chèn vào scene HyperFrames làm video layer. Công thức tĩnh, không cần biến hình, thì dùng KaTeX/MathJax trong HTML sẽ nhẹ hơn. Cài đặt cần Q duyệt (`AGENTS.md`).

## Ý tưởng video
- Loại: tech · Level: L2 · Track: python · Độ dài ước tính: 9 phút
- Tiêu đề: "Video toán kiểu 3Blue1Brown được làm bằng Python thế nào?"
- Dàn ý:
  - Mồi: một công thức tự biến thành công thức khác, từng ký hiệu bay về đúng chỗ.
  - Hứa: 10 dòng Python làm được cảnh đó.
  - Giải thích với sơ đồ động: Scene → Mobject → animation → frame → MP4; LaTeX → SVG → ký hiệu.
  - Code/demo: `MathTex` + `TransformMatchingTex` cho `(a+b)^2` → `a^2+2ab+b^2`.
  - So sánh: ManimGL vs ManimCE vs Motion Canvas.
  - Lỗi hay gặp: cài nhầm bản, thiếu LaTeX, render `-qh` quá lâu.
  - Chốt: toán là code, video là output.
- Sơ đồ động cần vẽ: đường đi LaTeX → SVG → Mobject.

## Nguồn
- https://github.com/3b1b/manim (README)
- https://github.com/ManimCommunity/manim (README)
- https://docs.manim.community/en/stable/faq/installation.html#different-versions
- https://github.com/3b1b/videos
