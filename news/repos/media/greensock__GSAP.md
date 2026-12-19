# greensock/GSAP

- Link: https://github.com/greensock/GSAP
- Nhóm: media · Ngôn ngữ: JavaScript · License: GreenSock standard "no charge" license (không phải MIT; miễn phí cả dùng thương mại theo README)
- Sao: 32,246 lúc 2026-12-14 · Release / commit mới nhất: `gsap` 3.15.1 (`package.json`), push 2026-11-04
- Đọc ngày: 2026-12-14

## Là gì
GSAP (GreenSock Animation Platform) là thư viện animation JavaScript không phụ thuộc framework: animate CSS, SVG, canvas, WebGL, màu, chuỗi, motion path và cả object JS thường. Lõi của nó là "bộ đổi thuộc tính tốc độ cao": đổi giá trị theo thời gian thật chính xác. Từ khi Webflow mua lại, toàn bộ GSAP miễn phí, kể cả các plugin trước đây phải trả tiền (SplitText, MorphSVG, …). (Nguồn: README repo)

Với code-ladder, điểm quan trọng nhất: **HyperFrames đã dùng GSAP làm runtime motion chính**. Các scene mẫu trong `.claude/skills/hyperframes/` nạp `gsap@3.14.2` từ jsDelivr và đăng ký `gsap.timeline({ paused: true })` vào `window.__timelines`.

## Vấn đề nó giải quyết
Animation bằng CSS transition/keyframes khó xếp chuỗi (cảnh A xong mới tới B, chồng 0,2 giây), khó tua tới một thời điểm bất kỳ và mỗi trình duyệt xử lý khác nhau. GSAP gom mọi tween vào một **timeline** có thể dừng, tua, đảo chiều, và tự xử lý khác biệt trình duyệt.

## Cách hoạt động
- `gsap.to / from / fromTo(target, vars, position)`: một tween đổi thuộc tính của target trong `duration`, theo một `ease`.
- `gsap.timeline()`: chứa nhiều tween, mỗi tween đặt ở một mốc thời gian tuyệt đối (`tl.to(el, {...}, 2.4)`) hoặc tương đối (`"<"`, `"+=0.3"`).
- Timeline `paused: true` không tự chạy; ai giữ timeline sẽ gọi `seek(t)` để vẽ đúng khung hình tại `t`.
- Plugin: SplitText (tách chữ thành từng ký tự hoặc từ để animate), MorphSVG (biến hình SVG), MotionPath (chạy theo đường cong), Flip (animate thay đổi layout), DrawSVG.

```mermaid
flowchart LR
  S[scene HTML] --> T["gsap.timeline({paused:true})"]
  T --> W["window.__timelines.main"]
  W --> H[HyperFrames renderer]
  H -->|"seek(t) cho từng frame"| F[frame PNG]
  F --> E[FFmpeg encode MP4]
```

HyperFrames tua timeline tới từng frame một cách độc lập, nên motion phải là hàm của thời gian, không phụ thuộc frame trước (`.claude/skills/hyperframes/references/runtimes.md`). Đây đúng là quy tắc "render từ `t`" trong `AGENTS.md`.

## Cài đặt và dùng thử
Lệnh từ README:
- CDN: `<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>`
- NPM: `npm install gsap`; React có `@gsap/react` với hook `useGSAP()`.
Trong repo này không cần cài gì thêm: scene HyperFrames nạp GSAP từ CDN. Chạy trên CPU (render bằng Chromium headless), không cần GPU rời.

## Ví dụ cụ thể
Mẫu scene HyperFrames (`references/format.md`):
```js
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
tl.fromTo("#title", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.6, ease: "power3.out" }, 0.2)
  .fromTo(".box", { scale: 0 }, { scale: 1, stagger: 0.1, ease: "back.out(1.4)" }, 1.0);
window.__timelines["main"] = tl;
```
Output: tiêu đề trượt lên ở 0,2 s, các khối bật ra lần lượt từ 1,0 s; render ở `t` nào cũng ra cùng một hình.

## So sánh
| GSAP (trong HyperFrames) | Motion Canvas | Manim |
|---|---|---|
| JavaScript, HTML/CSS/SVG | TypeScript, canvas riêng | Python, engine riêng |
| Timeline tua được, nhiều plugin | Generator `yield*`, editor xem trước | `self.play(...)` tuần tự |
| Đã có sẵn trong pipeline | Phải dựng project Vite riêng | Phải cài Python, FFmpeg, LaTeX |

Dùng GSAP cho mọi motion của scene 2D (chữ, sơ đồ, code highlight, mascot). Dùng Manim khi cần biến đổi công thức toán đẹp, rồi đưa clip vào HyperFrames.

## Hạn chế và rủi ro
- License không phải OSI: "standard no charge license" của GreenSock, cấm dùng để làm công cụ cạnh tranh với Webflow (chưa xác minh chi tiết điều khoản: https://gsap.com/standard-license). Dùng làm video thì không vướng.
- Lỗi hay gặp trong HyperFrames: đăng ký timeline trước khi build xong (scene trắng), dùng CSS `transform` trên phần tử GSAP cũng transform, `repeat: -1` (lặp vô hạn không render được).
- HyperFrames ghim `3.14.2`, bản mới là 3.15.1; không cần nâng nếu không có lý do.

## Dùng được cho code-ladder?
Có, đây là phần cốt lõi của pipeline video: mọi scene 2D trong `video-engine/scenes/` và `video/<format>/` dùng GSAP timeline. Cho việc học: ví dụ tốt cho track `nodejs` và `react` (L2: animation, `useGSAP`).

## Ý tưởng video
- Loại: tech · Level: L2 · Track: react · Độ dài ước tính: 8 phút
- Tiêu đề: "Timeline là gì? Vì sao animation web cần tua được như video"
- Dàn ý:
  - Mồi: CSS transition ba cảnh nối nhau, lệch 0,1 giây là vỡ.
  - Hứa: một timeline GSAP điều khiển mọi thứ, tua tới giây bất kỳ.
  - Giải thích với sơ đồ động: trục thời gian, các tween là thanh nằm trên trục, con trỏ `seek(t)`.
  - Code/demo: `fromTo`, `stagger`, vị trí `"<"` và `"+=0.3"`.
  - So sánh: CSS keyframes vs GSAP vs Motion Canvas.
  - Lỗi hay gặp: CSS transform xung đột, lặp vô hạn, đo layout trong `onUpdate`.
  - Chốt: animation là hàm của thời gian.
- Sơ đồ động cần vẽ: trục thời gian với tween và con trỏ seek.

## Nguồn
- https://github.com/greensock/GSAP (README, `package.json`)
- https://gsap.com/standard-license
- `.claude/skills/hyperframes/references/runtimes.md`, `.claude/skills/hyperframes/references/format.md`
