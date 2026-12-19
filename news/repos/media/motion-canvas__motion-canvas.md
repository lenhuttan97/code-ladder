# motion-canvas/motion-canvas

- Link: https://github.com/motion-canvas/motion-canvas
- Nhóm: media · Ngôn ngữ: TypeScript · License: MIT
- Sao: 21,013 lúc 2026-12-14 · Release / commit mới nhất: v3.17.2 (2024-12-14); commit tính năng cuối 2025-02-16, commit docs 2026-07-02
- Đọc ngày: 2026-12-14

## Là gì
Motion Canvas gồm hai thứ: một thư viện TypeScript dùng generator để lập trình animation, và một editor xem trước theo thời gian thật. Nó chuyên cho animation vector mang tính giải thích, đồng bộ với giọng đọc. Editor cho chỉnh vài thứ bằng tay (mốc thời gian theo audio) thay vì sửa code. (Nguồn: README repo)

## Vấn đề nó giải quyết
Video giải thích kỹ thuật cần sơ đồ, code và công thức chuyển động khớp từng câu nói. Làm tay trong phần mềm dựng phim thì chậm; viết code thuần thì khó canh theo audio. Motion Canvas cho viết bằng code nhưng canh thời gian trên editor có waveform.

## Cách hoạt động
- Monorepo: `core` (chạy và render animation), `2d` (renderer 2D và các node), `ui` (editor), `vite-plugin`, `player` (custom element để nhúng web).
- Scene là generator: `yield* circle().scale(2, 1)` chạy tween 1 giây rồi mới qua lệnh sau; `all(...)`, `sequence(...)` chạy song song hoặc so le.
- Node 2D sẵn có (`packages/2d/src/lib/components/`): `Rect`, `Circle`, `Line`, `Txt`, `Code`, `CodeBlock`, `Latex`, `Img`, `Video`, `SVG`, `Camera`, `Grid`, `Spline`, …
- `Latex.ts` dùng `mathjax-full` render TeX ra SVG ngay trong trình duyệt, không cần cài TeX Live.
- `Code` animate thay đổi code (thêm, xóa dòng, highlight), hợp với video lập trình.

```mermaid
flowchart LR
  S["scene.tsx (generator)"] --> C[core: thread + signal]
  C --> D[2d: Latex, Code, Rect…]
  D --> E[editor Vite: xem trước + audio]
  E --> R[render image sequence / video]
```

## Cài đặt và dùng thử
Theo docs (chưa chạy thử): `npm init @motion-canvas@latest`, rồi `npm start` mở editor. Cần Node.js. Render trong trình duyệt, chạy được trên CPU; render chậm hơn khi cảnh nặng (chưa xác minh).

## Ví dụ cụ thể
Mẫu theo docs (chưa chạy thử):
```tsx
import {makeScene2D, Latex} from '@motion-canvas/2d';
import {createRef} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  const tex = createRef<Latex>();
  view.add(<Latex ref={tex} tex="a^2 + b^2 = c^2" fill="white" fontSize={64} />);
  yield* tex().tex("c = \\sqrt{a^2 + b^2}", 1);
});
```
Output: công thức Pythagoras chuyển sang dạng khai căn trong 1 giây (API `tex(...)` có tween: chưa xác minh).

## So sánh
| Motion Canvas | HyperFrames + GSAP | Manim |
|---|---|---|
| TypeScript generator, editor riêng | HTML + GSAP timeline, đã có trong repo | Python, engine riêng |
| `Latex` (MathJax), `Code` animate code | Muốn công thức thì thêm KaTeX/MathJax vào HTML | `MathTex` + TeX Live, biến hình công thức đẹp nhất |
| Bảo trì chậm từ 2025 | Đang dùng | ManimCE bảo trì đều |

Dùng Motion Canvas khi muốn animate công thức và code trong cùng một chỗ, không cài TeX. Ở code-ladder, HyperFrames vẫn là engine chính; Motion Canvas chỉ đáng thêm nếu cần `Code`/`Latex` animation mà HyperFrames làm khó.

## Hạn chế và rủi ro
- Hoạt động chậm: release cuối 2024-12, commit tính năng cuối 2025-02. Coi như "ổn định nhưng ít phát triển".
- Là engine video thứ hai, chồng chức năng với HyperFrames: thêm nó tức là có hai cách làm scene.
- Không chạy trong pipeline `npx hyperframes render`: phải render ra clip rồi chèn vào.
- MathJax hỗ trợ phần lớn LaTeX toán, không phải mọi package TeX.

## Dùng được cho code-ladder?
Có, có điều kiện: làm clip công thức và code động cho track `llm` (attention, loss), `java`/`python` (độ phức tạp). Là ví dụ học generator và JSX cho track `nodejs`/`react` (L2). Không thay HyperFrames.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: nodejs · Độ dài ước tính: 7 phút
- Tiêu đề: "Generator trong JavaScript làm được cả… video"
- Dàn ý:
  - Mồi: một video giải thích được viết bằng `function*`.
  - Hứa: hiểu `yield*` qua một ví dụ có hình.
  - Giải thích với sơ đồ động: generator dừng ở mỗi `yield`, engine chạy tween rồi gọi `next()`.
  - Code/demo: scene Motion Canvas với `Latex` và `Code`.
  - So sánh: generator (Motion Canvas) vs timeline (GSAP).
  - Lỗi hay gặp: quên `yield*`, chạy song song mà không có `all`.
  - Chốt: generator là "hàm biết tạm dừng".
- Sơ đồ động cần vẽ: luồng `next()` ↔ `yield` giữa engine và scene.

## Nguồn
- https://github.com/motion-canvas/motion-canvas (README, `packages/2d/src/lib/components/Latex.ts`)
- https://motion-canvas.github.io (docs)
