# Năng lực asset tái sử dụng cho video bài học

- Ngày: 2026-12-17
- Phạm vi: chỉ đọc các skill/plugin đang có trong `.claude/skills/`, `skills-lock.json`,
  `video-engine/brand/` và cache registry ở `~/.hyperframes/cache/`.
- Mục đích: liệt kê những khối đã có thể tái sử dụng khi dựng cảnh video bài học,
  để scene template dùng lại thay vì dựng tay từ đầu.
- Kết luận ngắn: HyperFrames Registry đã có nhiều khối cho chuyển cảnh, chữ động,
  phụ đề, code, biểu đồ, nền và SFX. Phần còn thiếu nặng nhất cho video lập trình
  là sơ đồ kỹ thuật tổng quát, chạy code thật để lấy kết quả, phụ đề/TTS tiếng Việt
  tích hợp sẵn, bộ icon công nghệ và nhân vật động.

## Quy ước đọc bảng

- `npx hyperframes` trong tài liệu skill là cách viết tắt. Lệnh thật phải chạy qua
  launcher `node "<repo>/.claude/skills/hyperframes/scripts/plugin-cli.mjs" <command>`
  trong thư mục project HyperFrames, không chạy `npx hyperframes` trực tiếp trong
  project. Xem mục 3.
- `block`: file cảnh độc lập, cài vào `compositions/<name>.html`, gắn bằng
  `data-composition-src`.
- `component`: đoạn HTML/CSS/JS để chép vào cảnh, cài vào
  `compositions/components/<name>.html`.
- Cache registry đang có 448 item: 210 block và 238 component. Manifest đầy đủ có
  thêm 8 example (tổng 456); 8 example không nằm trong cache block/component.
- 210 block đều có kích thước cố định: 195 block `1920x1080`, 12 block `1080x1920`,
  1 block `1440x2560`, 1 block `1080x1350`, 1 block `1080x1080`. 238 component
  không khai báo kích thước, nên chúng nhận kích thước của cảnh host.
- Trong 448 item, 408 item không có trường `license`; 40 item có. Các item có
  `license` gồm 36 item `Apache-2.0 AND MIT`, 1 item `Apache-2.0`, 1 item
  `MIT AND OFL-1.1`, 1 item `OFL-1.1`, 1 item `MIT`. 27 item của tác giả Jake Moran
  không kèm `license`. Trừ khi cột Giấy phép ghi rõ, coi giấy phép là
  **(chưa xác minh)** và phải kiểm tra nguồn trước khi xuất bản.
- `add` cần mạng, kể cả item đã từng cài. `catalog` tìm offline từ cache.
- “Offline/CPU” nghĩa là sau khi `add`, file là HTML/CSS/JS chạy trong Chromium
  local. Block shader/WebGPU/Three.js vẫn cần GPU hoặc software GL; tốc độ và độ
  ổn định trên máy không có GPU rời là **(chưa xác minh)**.
- `sigma`, `last30days`, `remotion-to-hyperframes` không phải nguồn asset cho video
  bài học. `sigma` là skill gia sư, `last30days` là skill nghiên cứu,
  `remotion-to-hyperframes` là skill chuyển code Remotion.

## 1. Bảng theo nhóm asset

### 1.1 Chuyển cảnh (`transition`)

Có 52 item gắn tag `transition`: 33 block và 19 component. Ngoài ra có 13 block
`transitions-*` là showcase/contact sheet để xem trước, không phải transition để
dùng trực tiếp.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `glitch`, `whip-pan`, `cinematic-zoom`, `chromatic-radial-split`, `flash-through-white`, `light-leak`, `ripple-waves`, `sdf-iris`, `swirl-vortex`, `thermal-distortion` | `catalog --tag transition --json`; `add <name>` | Chuyển cảnh bằng shader: glitch, zoom blur, flash, light leak, ripple, iris, vortex, heat haze | 16:9 `1920x1080`; 9:16 **không** (block cố định, phải dựng lại/scale) | Sau `add` thì offline; cần WebGL/WebGPU, CPU software GL chậm **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `transitions-3d`, `transitions-blur`, `transitions-cover`, `transitions-destruction`, `transitions-dissolve`, `transitions-distortion`, `transitions-grid`, `transitions-light`, `transitions-mechanical`, `transitions-other`, `transitions-push`, `transitions-radial`, `transitions-scale` | `catalog --tag transition --json`; `add <name>` | Showcase nhiều kiểu transition trong một block; dùng để chọn kiểu và xem nhịp, không dùng làm cảnh cuối | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; block shader dùng GPU/WebGPU **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `fade-through`, `iris-reveal`, `match-cut`, `whip-pan-cut`, `grid-pixelate-wipe`, `halftone-dissolve`, `cut-the-curve`, `text-match-cut`, `morph-swap`, `curtain-reveal`, `paper-collage-reveal` | `catalog --type component --tag transition --json`; `add <name>` | Chuyển cảnh dạng primitive/HTML/CSS/GSAP, dễ ghép vào cảnh có sẵn | Component nhận kích thước host; 9:16 dùng được nếu host 1080×1920, phải kiểm từng item | Sau `add` thì offline; HTML/CSS/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `beat-freeze-cut`, `code-slice-hero`, `editorial-flash-overlay`, `organic-light-leak-overlay`, `hw-scribble-transition`, `mk-clone-wall-transition`, `parallax-device-dive` | `catalog --query "<intent>" --json`; `add <name>` | Chuyển cảnh gắn nhịp nhạc, overlay flash/light leak, chuyển cảnh viết tay, word wall, parallax | Chủ yếu 16:9 `1920x1080`; 9:16 **không** với block | Sau `add` thì offline; block có GSAP/CSS, một số dùng shader/3D **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |

### 1.2 Chữ, kinetic type và title card

Có 45 item gắn tag `typography`, 125 item gắn `motion-primitive`, 15 item gắn
`title-card`, 8 item gắn `text-effects`, 5 item gắn `kinetic-type`. Phần lớn là
component; block chữ thường cố định 16:9.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `kinetic-type-swap`, `kinetic-center-build`, `variable-axis-type`, `weight-wave`, `line-swap`, `per-word-rise`, `bottom-up-letters`, `headline-slam`, `char-slam-explode` | `catalog --tag kinetic-type --json`; `catalog --tag text-effects --json`; `add <name>` | Chữ động: đổi từ trong câu, dựng câu theo nhịp, morph trục biến thiên, nhấn từng từ, slam/scatter | Component nhận kích thước host; `weight-wave` là block `1920x1080`. 9:16: component dùng được, phải kiểm; block không | Sau `add` thì offline; HTML/CSS/GSAP chạy CPU | `kinetic-center-build` ghi `MIT` (tác giả Remocn); `weight-wave` ghi `OFL-1.1`; còn lại không ghi **(chưa xác minh)** | `add` cần mạng; không cần key |
| `typewriter`, `scramble-reveal`, `matrix-decode`, `caret-swap`, `text-shimmer`, `shimmer-sweep`, `blur-out-up`, `soft-blur-in`, `staggered-fade-up`, `marker-highlight`, `inline-highlight`, `vox-annotate`, `yt-feather-highlight` | `catalog --query "<text effect>" --json`; `add <name>` | Hiện chữ theo kiểu gõ máy, giải mã, nhấp nháy, sweep sáng, mờ dần, highlight bút dạ, annotate | Component nhận kích thước host; 9:16 dùng được nếu chữ đủ lớn và nằm trong safe zone | Sau `add` thì offline; CSS/GSAP/canvas chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `hw-title`, `hw-write-title`, `hw-path-text`, `hw-arrow`, `hw-box-label`, `hw-callout-circle`, `hw-underline`, `hw-boil` | `catalog --tag handwritten --json`; `add <name>` | Chữ/đường nét viết tay: title viết tay, chữ chạy theo SVG path, mũi tên, khung, khoanh vùng, gạch chân, jitter | Block `1920x1080`; component nhận kích thước host. 9:16: component dùng được, block không | Sau `add` thì offline; SVG/GSAP/CSS chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `canopy-part-title`, `code-slice-hero`, `extruded-logo`, `glass-hero`, `glass-shard-title`, `split-flap-board`, `wireframe-portal-title`, `yt-prism-title`, `logo-outro`, `cta-close`, `cta-lockup`, `logo-brand-close` | `catalog --tag title-card --json`; `add <name>` | Title card/hero/outro: headline lớn, logo 3D, split-flap, prism, CTA kết video | Block chủ yếu `1920x1080`; `cta-close`, `cta-lockup`, `logo-brand-close` là component. 9:16: block không, component phải kiểm | Sau `add` thì offline; một số block dùng WebGL/3D, CPU chậm **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)**; `weight-wave` và font trong preset có OFL | `add` cần mạng; không cần key |
| `code-editorial` frame preset | `.claude/skills/hyperframes/assets/frame-presets/code-editorial/FRAME.md`, `caption-skin.html`, `frame-showcase.html`; chép `FRAME.md` thành `frame.md` ở project | Bộ look đã được repo chọn: giấy kem, ink, coral tiết chế, EB Garamond + Inter + JetBrains Mono, navy cho code | 16:9 là chính; FRAME.md có hướng dẫn 9:16 và 1:1 nhưng chỉ là guidance, phải kiểm lại | Offline; đọc spec + font local, không cần CPU đặc biệt | Nội dung preset không ghi giấy phép riêng **(chưa xác minh)**; font kèm preset có OFL | Không cần mạng nếu dùng font local |
| `video-engine/brand/fonts/*.ttf` | `video-engine/brand/fonts/EBGaramond-VF.ttf`, `EBGaramond-Italic-VF.ttf`, `Inter-VF.ttf`, `JetBrainsMono-VF.ttf` + file OFL | Font đầy đủ tiếng Việt cho tiêu đề/thân/code; thay font preset vì font preset thiếu dấu | Mọi khổ | Offline, CPU | SIL OFL 1.1 (có file giấy phép trong thư mục) | Không cần mạng |

### 1.3 Phụ đề và kiểu phụ đề

Có 16 component gắn tag `caption-style`; tất cả là component, không có block.
Ngoài ra có `caption-blend-difference` (tag `text-effect`) và caption skin của
preset `code-editorial`.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `caption-pill-karaoke`, `caption-highlight`, `caption-editorial-emphasis`, `caption-weight-shift` | `catalog --tag caption-style --json`; `add <name>` | Karaoke trong pill, sweep nền đỏ kiểu TikTok, hai font có cỡ tương phản, chuyển weight giữa dòng | Component nhận kích thước host; 9:16 dùng được, phải kiểm safe zone | Sau `add` thì offline; CSS/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `caption-neon-glow`, `caption-neon-accent`, `caption-glitch-rgb`, `caption-matrix-decode`, `caption-texture`, `caption-gradient-fill`, `caption-particle-burst`, `caption-emoji-pop` | `catalog --tag caption-style --json`; `add <name>` | Phụ đề hiệu ứng: neon, RGB glitch, giải mã ký tự, texture mask, gradient, particle, emoji | Component; 9:16 dùng được, phải kiểm | Sau `add` thì offline; CSS/canvas/GSAP chạy CPU; particle nhiều có thể chậm **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)**; texture đi kèm có giấy phép riêng chưa rõ **(chưa xác minh)** | `add` cần mạng; không cần key |
| `caption-clip-wipe`, `caption-kinetic-slam`, `caption-camera-follow`, `caption-parallax-layers` | `catalog --tag caption-style --json`; `add <name>` | Wipe từng từ, một từ full-screen, caption chạy trong không gian lớn, lớp 3D sau nhân vật | Component; `caption-camera-follow` có tag `portrait`; còn lại phải kiểm 9:16 | Sau `add` thì offline; CSS/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `caption-blend-difference` | `catalog --tag text-effect --json`; `add caption-blend-difference` | Chữ tự đảo màu bằng `mix-blend-mode: difference` trên nền sáng/tối | Component; 9:16 phải kiểm | Sau `add` thì offline; CSS chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `code-editorial/caption-skin.html` | `.claude/skills/hyperframes/assets/frame-presets/code-editorial/caption-skin.html` | Caption skin lower-third theo look code-editorial: card kem, hairline, underline coral, chữ EB Garamond/Inter | 16:9 là chính; 9:16 theo FRAME.md là guidance | Offline; là reference code, không mount trực tiếp | Nội dung preset không ghi riêng **(chưa xác minh)**; font OFL | Không cần mạng nếu thay CDN GSAP bằng runtime của project |

Phụ đề cần transcript từng từ. `transcribe` mặc định dùng `small.en` và sẽ dịch
tiếng Việt sang tiếng Anh, nên bắt buộc chỉ định model/ngôn ngữ.

| Công cụ | Lệnh / đường dẫn | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `hyperframes transcribe` | `transcribe <file> --model small --language vi --json` | Whisper/Parakeet tạo word timestamps; ghi `assets/transcript.json`, có `--to srt|vtt` | Mọi khổ | Parakeet nếu đã cài, nếu không whisper.cpp; model tải lần đầu, whisper.cpp build lần đầu nên cần mạng lần đầu; sau đó CPU | Công cụ/model có giấy phép riêng **(chưa xác minh)** | Không cần API key; `--engine heygen` thì cần đăng nhập HeyGen |
| `voice/tts.py` (repo) | `cd voice && uv run python tts.py <in.txt> <out.wav> --voice "Hải Đăng"` | VieNeu-TTS đọc tiếng Việt trên CPU; 25 giọng mẫu, mặc định Hải Đăng | Mọi khổ (audio) | Offline sau khi cache model (~581 MB lần đầu); CPU, ~1.5 GB RAM theo docs | Model VieNeu có giấy phép riêng **(chưa xác minh)** | Không cần API key; lần đầu cần mạng để tải model |
| `hyperframes tts` (Kokoro) | `tts "<text>" -o narration.wav` | TTS local Kokoro, không word timestamps | Mọi khổ (audio) | Offline sau khi cài `kokoro-onnx`, `soundfile`; CPU | Kokoro/model có giấy phép riêng **(chưa xác minh)** | Không cần key; hỗ trợ tiếng Việt **(chưa xác minh)** |
| `heygen-tts.mjs` | `node .claude/skills/media-use/audio/scripts/heygen-tts.mjs script.txt -o narration.wav --words narration.words.json` | HeyGen TTS + word timestamps trong một lần gọi | Mọi khổ (audio) | Không offline; cần mạng | Theo điều khoản HeyGen **(chưa xác minh)** | Cần đăng nhập HeyGen hoặc `HEYGEN_API_KEY`/`HYPERFRAMES_API_KEY` |

### 1.4 Sơ đồ, flow và annotation

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `flowchart`, `flowchart-vertical` | `catalog --query "animated decision tree" --json`; `add flowchart` / `add flowchart-vertical` | Cây quyết định có connector SVG, node sticky note, cursor tương tác, gõ chữ sửa lỗi | `flowchart` 16:9 `1920x1080`; `flowchart-vertical` 9:16 `1440x2560` (không phải 1080×1920) | Sau `add` thì offline; HTML/SVG/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `hw-pipeline` | `catalog --query "handwritten pipeline" --json`; `add hw-pipeline` | Các hộp vẽ tay có nhãn, nối bằng connector cong, vẽ lần lượt từ danh sách node | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; SVG/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `exploded-stack` | `catalog --query "exploded stack layers" --json`; `add exploded-stack` | Các lớp isometric tách ra, có nhãn từng lớp, giữ rồi gộp lại | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; HTML/CSS/3D nhẹ, CPU được **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `before-after-wipe`, `comparison-split`, `split-tilt-cards`, `focus-swap` | `catalog --query "compare before after" --json`; `add <name>` | So sánh hai trạng thái/hai panel, wipe, card nghiêng, đổi focus | Component nhận kích thước host; 9:16 dùng được, phải kiểm | Sau `add` thì offline; CSS/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `cursor-annotate`, `vox-annotate`, `yt-circle-pointer`, `hw-callout-circle`, `hw-arrow`, `hw-box-label`, `hw-underline` | `catalog --query "annotate" --json`; `add <name>` | Khoanh, mũi tên, underline, callout, con trỏ chỉ vào vùng nội dung | Component nhận kích thước host; 9:16 phải kiểm | Sau `add` thì offline; SVG/CSS/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `us-map`, `us-map-bubble`, `us-map-flow`, `us-map-hex`, `world-map`, `spain-map` | `catalog --tag map --json`; `add <name>` | Bản đồ choropleth/bubble/flow có reveal, nhãn, legend; `world-map` có globe inset | Tất cả `1920x1080`; 9:16 **không** | Sau `add` thì offline; SVG/D3/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)**; dữ liệu bản đồ có nguồn riêng **(chưa xác minh)** | `add` cần mạng; không cần key |
| `decision-tree` (example) | Cache example `examples__decision-tree`; lệnh cài example chưa được tài liệu hóa rõ | Flowchart mẫu có nhánh; dùng tham khảo cách dựng | Theo file example | Chưa xác minh | Chưa xác minh | Chưa xác minh |

### 1.5 Biểu đồ, dữ liệu và bộ đếm số

Có 16 item gắn tag `data`, 6 item gắn `chart`. Block biểu đồ thường cố định
16:9; component nhận kích thước host.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `data-chart`, `bar-chart-race`, `mk-line-graph`, `mk-progress-stat`, `oscilloscope-trace`, `week-in-merges` | `catalog --tag chart --json`; `add <name>` | Bar+line chart, bar race, line graph, big stat + progress, oscilloscope, merge activity | `data-chart`/`bar-chart-race`/`mk-line-graph`/`mk-progress-stat`/`oscilloscope-trace` là `1920x1080`; `week-in-merges` là `1080x1350` (4:5, không phải 9:16) | Sau `add` thì offline; SVG/canvas/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `animated-bar-chart`, `chart-story`, `decline-chart` | `catalog --tag data --json`; `add <name>` | Bar chart nhỏ, chart kể chuyện theo thứ tự đọc, line đi xuống cùng số đếm | Component; 9:16 dùng được, phải kiểm | Sau `add` thì offline; CSS/SVG/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `count-up`, `number-wheel`, `number-pop-in`, `conic-progress-ring`, `star-rating-fill` | `catalog --tag data --json`; `catalog --query "counter" --json`; `add <name>` | Đếm số, guồng số, số pop-in, vòng tiến độ, sao đánh giá | Component; 9:16 dùng được, phải kiểm | Sau `add` thì offline; CSS/SVG/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |

### 1.6 Code block và terminal

Có 11 block gắn tag `code`; tất cả là `1920x1080`. Có 2 component terminal.
Không có block code nào ở 9:16.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `code-snippet-dark-2026`, `code-snippet-dark-modern`, `code-snippet-apple-terminal-pro` | `catalog --tag code --json`; `add <name>` | Workbench VS Code/Apple Terminal với chrome, gõ từng ký tự, theme tối/terminal | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; HTML/CSS/JS chạy CPU; Shiki/highlight đi kèm cần kiểm **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `code-diff`, `code-highlight`, `code-morph`, `code-scroll`, `code-typing` | `catalog --tag code --json`; `add <name>` | Diff đỏ/xanh, highlight một dòng, morph snippet, scroll file dài, gõ code | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; HTML/CSS/JS chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `code-3d-extrude`, `code-particle-assemble`, `code-shader-dissolve` | `catalog --tag code --json`; `add <name>` | Code trên slab 3D, particle bay thành glyph, shader dissolve | 16:9 `1920x1080`; 9:16 **không** | Sau `add` thì offline; cần WebGL/WebGPU/3D, CPU software chậm **(chưa xác minh)** | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `code-terminal-run`, `terminal-simulator` | `catalog --query "terminal" --json`; `add <name>` | Terminal giả lập: gõ lệnh, stream log; deterministic theo timeline | Component; 9:16 dùng được nếu chữ đủ lớn | Sau `add` thì offline; HTML/CSS/JS chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |

### 1.7 Nền và texture

Có 34 item gắn `background`, 19 item gắn `texture`, 20 item gắn `shader`.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `aurora`, `mesh-gradient`, `flowing-gradient`, `plasma`, `halftone-field`, `marble`, `water`, `thin-film`, `sine-wave`, `starfield`, `lens-flare`, `nebula`, `spiral`, `voronoi`, `worley-noise` | `catalog --tag background --json`; `add <name>` | Phần lớn là nền WebGPU/WebGL shader: aurora, mesh gradient, plasma, halftone, marble, water, starfield, noise... | 16:9 `1920x1080`; 9:16 **không** với block | Sau `add` thì offline; cần WebGPU/GPU; CPU software GL chậm/không ổn định **(chưa xác minh)** | Các item shader có ghi `Apache-2.0 AND MIT`; item khác không ghi **(chưa xác minh)** | `add` cần mạng; không cần key |
| `aurora-drift`, `grain-overlay`, `grain-field`, `dynamic-grid`, `beat-pulse-background`, `ascii-render-pass`, `ordered-dither-pass`, `filmed-screen`, `yt-screen-warp` | `catalog --tag background --json`; `add <name>` | Nền/overlay CSS/canvas: aurora nhẹ, film grain, grid, pulse theo beat, ASCII, dither, filmed-screen, scanline | Component; 9:16 dùng được, phải kiểm | Sau `add` thì offline; CSS/canvas/GSAP chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |
| `texture-mask-text`, `caption-texture` | `catalog --query "texture mask" --json`; `add <name>` | Mặt nạ texture lên chữ: 66 mask từ ambientCG; caption texture có 6 texture (lava, marble, metal, wood, concrete...) | Component; 9:16 phải kiểm | Sau `add` thì offline; CSS mask/GSAP chạy CPU | Texture/asset đi kèm có giấy phép riêng **(chưa xác minh)** | `add` cần mạng; không cần key |
| `snow`, `yt-lcd-background`, `organic-light-leak-overlay`, `editorial-flash-overlay`, `freeze-frame-dressing` | `catalog --query "<overlay>" --json`; `add <name>` | Overlay tuyết, LCD/scanline, light leak hữu cơ, flash biên tập, dressing cho freeze frame | Chủ yếu 16:9 `1920x1080`; 9:16 **không** với block | Sau `add` thì offline; CSS/canvas chạy CPU | Không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |

### 1.8 Icon, ảnh và logo

Không có bộ icon công nghệ hay ảnh nào đóng gói sẵn trong repo. Nguồn ảnh/icon/logo
là `media-use`, chạy qua mạng hoặc cache local.

| ID / tên | Đường dẫn hoặc lệnh registry | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `media-use resolve --type image` / `--type icon` | `media-use resolve --type image --intent "<desc>" --project <dir>`; `--type icon` tương tự | Tìm ảnh/icon trong HeyGen asset search (75k+), fallback mflux hoặc Codex nếu có | Ảnh trả về file, host tự đặt khổ; 9:16 phải crop/cover | Không offline lần đầu; `--local-only` chỉ dùng cache/local; ảnh đã resolve thì render không fetch | Theo nguồn: HeyGen **(chưa xác minh)**; mflux/FLUX **(chưa xác minh)** | Cần đăng nhập HeyGen + `heygen` CLI ≥0.3.0; local fallback cần cài mflux/Codex |
| `media-use resolve --type logo` | `media-use resolve --type logo --entity <name> --intent "<desc>" --project <dir>` | Lấy logo theo thứ tự theSVG → GitHub org avatar → domain favicon; không vẽ lại logo | File ảnh/SVG, host tự đặt; 9:16 phải kiểm | Không offline lần đầu; cache local sau khi resolve | Logo thuộc chủ sở hữu; theSVG/favicon có điều kiện riêng **(chưa xác minh)** | Cần mạng; không cần API key |
| `media-use generate --type image` | `media-use generate --type image --prompt "<desc>" --out assets/plate.png --plan` | Tạo ảnh mới bằng HeyGen; có `--reference`, `--aspect`... | Tùy model; `--aspect` hỗ trợ 16:9/9:16 | Không offline; trả file local | Theo điều khoản HeyGen **(chưa xác minh)** | Cần đăng nhập HeyGen; tốn credits |
| `mflux` local (FLUX) | `uv venv ~/.venvs/mflux && VIRTUAL_ENV=~/.venvs/mflux uv pip install mflux==0.9.6` | Tạo ảnh local khi HeyGen không có/không dùng | Tùy model/RAM; 9:16 phải chọn aspect | Offline sau khi cài/model cache; chạy CPU/RAM theo ladder **(chưa xác minh)** | FLUX model license **(chưa xác minh)** | Không cần API key; cần cài đặt |
| `carousel-*`, `gallery-tunnel`, `logo-wall`, `mk-placeholder-grid` | `catalog --tag images --json`; `catalog --tag logo --json`; `add <name>` | Block trình diễn ảnh/logo: carousel vòng, orbit, tunnel, logo wall, placeholder grid | Hầu hết block `1920x1080`; 9:16 **không** với block | Sau `add` thì offline; HTML/CSS/GSAP/3D chạy CPU/GPU tùy block | Phần lớn không ghi metadata **(chưa xác minh)** | `add` cần mạng; không cần key |

### 1.9 SFX

SFX không sinh bằng model. `media-use/audio/scripts/audio.mjs` dùng
`lib/sfx.mjs` và `lib/openverse.mjs`; **không có** lệnh `npx hyperframes sfx`.

Thứ tự resolve của `media-use resolve --type sfx`: HeyGen sound catalog (khi đã
đăng nhập) → Openverse → thư viện bundled 19 file → local sound index (nếu có).
Engine audio trong `audio_request.json` dùng Openverse trước, rồi bundled khi
Openverse lỗi/rate limit/không khớp.

- `OPENVERSE_SFX_LICENSES = new Set(["cc0", "by"])` trong
  `.claude/skills/media-use/audio/scripts/lib/openverse.mjs`.
- `BUNDLED_SFX_DIR` trong `.claude/skills/media-use/audio/scripts/lib/sfx.mjs`
  trỏ tới `.claude/skills/media-use/audio/assets/sfx`.
- SFX volume mặc định `0.35`, nằm dưới voice + BGM.
- Openverse chỉ dùng CC0/CC BY; CC BY phải ghi credit vào `assets/sfx/CREDITS.md`.
- Openverse ẩn danh giới hạn 20 lượt tìm/phút và 200 lượt/ngày; quá giới hạn thì
  dùng thư viện bundled.
- Tài liệu `sfx.md` ghi “21 curated files” nhưng thực tế có 19 file `.mp3` và
  manifest có 19 key. Con số đúng theo file là **19**.

| ID / tên | Đường dẫn hoặc lệnh | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| `media-use resolve --type sfx` | `media-use resolve --type sfx --intent "whoosh" --project <dir>` | Tìm SFX theo mô tả; ưu tiên HeyGen, rồi Openverse, rồi bundled | Audio, mọi khổ | Không offline nếu chưa cache; `--local-only` dùng bundled/cache | CC0/CC BY với Openverse; Pixabay với bundled; HeyGen **(chưa xác minh)** | HeyGen cần đăng nhập; Openverse không cần key; bundled không cần mạng |
| `audio.mjs` + `lines[].sfx` | `node .claude/skills/media-use/audio/scripts/audio.mjs --request ./audio_request.json --out ./audio_meta.json` | Resolve toàn bộ cue SFX, ghi `audio_meta.sfx[]`, copy file vào `assets/sfx/` | Audio, mọi khổ | Openverse cần mạng; bundled offline; CPU | Như trên | Như trên |

Thư viện bundled 19 file, tất cả `.mp3`, theo `manifest.json`:

| Key | Thời lượng | Dùng cho |
|---|---:|---|
| `chime` | 2.50 s | Chốt tích cực, xác nhận, chuyển nhẹ |
| `click` | 0.37 s | Click UI rõ, button/toggle/selection |
| `click-soft` | 0.37 s | Click UI nhẹ, chọn nhẹ |
| `error` | 1.62 s | Lỗi, trạng thái sai, ngắt glitch |
| `glitch-1` | 2.64 s | Glitch số mạnh, reveal đột ngột |
| `glitch-2` | 3.50 s | Glitch dài, chuyển cảnh hỗn loạn |
| `glitch-3` | 3.10 s | Glitch texture nhẹ, nằm dưới âm thanh khác |
| `impact-bass-1` | 2.12 s | Impact bass, logo/headline slam |
| `impact-bass-2` | 2.59 s | Impact bass có swell ngắn trước cú đánh |
| `key-press` | 0.40 s | Một phím bấm, nhịp gõ terminal |
| `notification` | 2.46 s | Thông báo, message, toast/badge |
| `ping` | 1.32 s | Ping điện tử, nhấn reveal/data point |
| `pop` | 0.72 s | Pop cho chip/tag/badge xuất hiện |
| `riser` | 10.03 s | Riser build dài, đặt tại `climax − 10.03 s` |
| `sparkle` | 1.80 s | Sparkle/shine cho hero element |
| `typing` | 1.50 s | Chuỗi gõ bàn phím, code/text typing |
| `whoosh` | 0.57 s | Whoosh/impact nhanh, reveal hoặc hard transition |
| `whoosh-cinematic` | 5.54 s | Whoosh build dài cho chuyển cảnh lớn |
| `whoosh-short` | 0.57 s | Whoosh ngắn, swipe/slide nhanh |

Giấy phép bundled: **Pixabay Content License**, dùng thương mại và phi thương
mại, được sửa/remix và phân phối trong video, không bắt buộc ghi công (theo
`audio/assets/sfx/CREDITS.md`).

### 1.10 BGM

Không có file nhạc nền nào đóng gói trong repo, chỉ có hai sting thương hiệu.
Không có lệnh `npx hyperframes bgm`; BGM do audio engine hoặc `media-use resolve`
xử lý.

| ID / tên | Đường dẫn hoặc lệnh | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| HeyGen music catalog | `media-use resolve --type bgm --intent "upbeat tech launch" --project <dir>` | Tìm nhạc theo mood/tempo, tải track đầu phù hợp; mặc định khi đã đăng nhập | Audio, mọi khổ | Không offline; cần mạng; CPU chỉ để xử lý file | Theo điều khoản HeyGen **(chưa xác minh)** | Cần đăng nhập HeyGen |
| Lyria (Gemini) | Audio engine, `bgm.mode: "generate"`; cần `$GEMINI_API_KEY` hoặc `$GOOGLE_API_KEY` + `google-genai` | Sinh nhạc theo prompt, realtime stream | Audio, mọi khổ | Không offline; CPU/GPU tùy môi trường; cần mạng | Model/Google terms **(chưa xác minh)** | Cần Gemini API key |
| MusicGen small | Audio engine fallback; cần `transformers`, `torch`, `soundfile`, `numpy` | Sinh nhạc local từ prompt, ~300 MB model lần đầu; CPU chậm | Audio, mọi khổ | Offline sau khi cài/model cache; CPU chậm | Model license **(chưa xác minh)** | Không cần API key; cần cài dependency |
| `intro-sting.wav`, `outro-sting.wav` | `video-engine/brand/intro-sting.wav`, `video-engine/brand/outro-sting.wav` | Sting mở/kết thương hiệu, dài 2.50 s và 2.54 s | Audio, mọi khổ | Offline, CPU | Asset của repo; không có file giấy phép riêng **(chưa xác minh)** | Không cần mạng |

Mức volume mặc định của engine: `BGM_BED_VOLUME` = `0.12` khi có voice,
`BGM_SILENT_VOLUME` = `0.9` khi video không lời. Khi BGM sinh nền, phải chạy
`wait-bgm.mjs` trước khi dựng cảnh.

### 1.11 Mascot và nhân vật

| ID / tên | Đường dẫn hoặc lệnh | Chức năng | 16:9 / 9:16 | Offline / CPU | Giấy phép | Mạng / API key |
|---|---|---|---|---|---|---|
| Mascot đầu | `video-engine/brand/mascot/{neutral,talk,happy,surprised,thinking,oops}.svg` | Đầu nhân vật chibi đội nón lá, nền trong suốt, 6 biểu cảm | SVG, mọi khổ; 9:16 dùng được | Offline, CPU | Asset của repo; không có file giấy phép riêng **(chưa xác minh)** | Không cần mạng |
| Mascot toàn thân | `video-engine/brand/mascot/full/{stand,wave,point,think,cheer,shrug}.svg` | Toàn thân 800×1300, nền trong suốt, 6 tư thế | SVG, mọi khổ; 9:16 dùng được | Offline, CPU | Asset của repo; không có file giấy phép riêng **(chưa xác minh)** | Không cần mạng |
| Avatar kênh | `video-engine/brand/avatar.svg`, `avatar.png` | Ảnh đại diện kênh; PNG 800×800 xuất bằng Chromium | Mọi khổ | Offline, CPU | Asset của repo; không có file giấy phép riêng **(chưa xác minh)** | Không cần mạng |
| `build_mascot.py` | `python3 video-engine/brand/build_mascot.py` | Sinh lại avatar + toàn bộ SVG biểu cảm/tư thế; chỉ dùng Python stdlib | Mọi khổ | Offline, CPU | Asset của repo **(chưa xác minh)** | Không cần mạng |
| `lottie-character-walk` | `catalog --query "character walk" --json`; `add lottie-character-walk` | Nhân vật flat có khớp, đi bộ, dừng, chỉ vào card; Lottie | 16:9 `1920x1080`; 9:16 **không** với block | Sau `add` thì offline; Lottie/CPU **(chưa xác minh)** | `Apache-2.0` | `add` cần mạng; không cần key |
| `media-use generate --type avatar` | `media-use generate --type avatar --avatar <look id> --script "…" --voice <voice id> --out assets/host.mp4` | Người dẫn ảo HeyGen, có thể lipsync | Tùy aspect; hỗ trợ 16:9/9:16 | Không offline; render cloud | Theo điều khoản HeyGen **(chưa xác minh)** | Cần đăng nhập HeyGen; tốn credits |

## 2. Khoảng trống cho video bài học lập trình

1. **Sơ đồ kỹ thuật tổng quát**: registry chỉ có `flowchart` (cây quyết định),
   `flowchart-vertical`, `hw-pipeline` (danh sách node cố định), `exploded-stack`
   và các annotation lẻ. Không có builder cho sơ đồ kiến trúc nhiều node, mũi tên
   dữ liệu chạy theo lời đọc, sequence diagram, state machine, call stack, memory
   heap/pointer, cây, hoặc auto-layout từ Mermaid/Graphviz/DOT. Muốn kiểu
   ByteByteGo phải tự dựng HTML/SVG/GSAP cho từng cảnh.
2. **Chạy code thật để lấy kết quả**: block code là template có snippet cứng, gõ
   chữ và highlight theo timeline; không có block nào chạy `code/` của bài, bắt
   stdout/exit code/test, hay ánh xạ dòng đang chạy và giá trị biến vào animation.
   `terminal-simulator` chỉ gõ lệnh/log theo kịch bản, không phải PTY thật. Quy
   trình bài học yêu cầu code lấy từ `code/` và test pass; hiện phải dán tay và
   canh thời gian bằng tay.
3. **Code dọc 9:16**: toàn bộ 11 block code là `1920x1080`, không có template
   9:16. Video TikTok phải tự thu nhỏ/reflow code, kiểm chữ tối thiểu và safe
   zone; chưa có block so sánh code nhiều ngôn ngữ (Java/Python/Node.js) dạng
   side-by-side theo từng dòng.
4. **Tiếng Việt trong TTS/phụ đề**: `media-use` không có TTS tiếng Việt local
   native; Kokoro tiếng Việt **(chưa xác minh)**; HeyGen/ElevenLabs/Gemini cần
   mạng/key/credits. Repo có `voice/tts.py` VieNeu-TTS nhưng nằm ngoài pipeline
   `audio_meta.json`, nên phải transcribe lại để có word timestamps. `transcribe`
   mặc định `small.en` sẽ dịch sang tiếng Anh nếu không truyền
   `--model small --language vi`. Caption style trong registry chỉ là hiệu ứng
   hình, không có style nào xử lý riêng dấu tiếng Việt/ngắt câu tiếng Việt.
5. **Font tiếng Việt**: preset `code-editorial` và font đi kèm preset thiếu
   `ă đ ơ ư` và dấu; phải dùng `video-engine/brand/fonts/` (EB Garamond, Inter,
   JetBrains Mono bản đầy đủ, OFL). Caption skin của preset cũng chỉ là reference,
   phải thay font/token trước khi dùng.
6. **Icon/logo công nghệ**: không có bộ icon đóng gói cho Java, Python, Node.js,
   PostgreSQL, Redis, Docker, Kafka... `media-use resolve --type icon` cần
   HeyGen + `heygen` CLI ≥0.3.0 và mạng; logo cần theSVG/GitHub/favicon và phải
   kiểm quyền thương hiệu. Không có ảnh/photo bundled; local mflux chưa cài, cần
   cài/RAM.
7. **Nhân vật động**: mascot hiện chỉ có SVG tĩnh 6 biểu cảm + 6 tư thế, không có
   rig, blink, mouth shape hay lip-sync. `lottie-character-walk` là nhân vật flat
   chung, 16:9, không phải mascot chibi của kênh. Không có template dựng cảnh
   mascot nói chuyện theo word timestamps.
8. **BGM/SFX**: bundled SFX đủ cho click/gõ/chuyển cảnh nhưng không có nhạc nền
   bundled; BGM phụ thuộc HeyGen catalog (cần đăng nhập, giấy phép chưa xác minh)
   hoặc Lyria/MusicGen (key/CPU chậm, giấy phép chưa xác minh). SFX bundled không
   có loop typing dài; `typing` chỉ 1.5 s, phải lặp/ghép.
9. **Giấy phép registry**: 408/448 item không khai báo license; 27 item của Jake
   Moran không kèm license; nhiều texture/asset đi kèm có nguồn riêng. Trước khi
   xuất bản phải ghi lại nguồn từng asset và kiểm giấy phép **(chưa xác minh)**.
10. **Điều kiện chạy**: `catalog` tìm offline nhưng `add` cần mạng, kể cả item đã
    cài trước đó. Repo chưa có project HyperFrames nào trong `video-engine/scenes/`
    (chỉ có `.gitkeep`); mỗi bài tạo project riêng theo `docs/video-workflow.md`.
    Block shader/WebGPU/3D có thể không chạy tốt trên máy CPU không GPU rời
    **(chưa xác minh)**; ưu tiên CSS/SVG/GSAP cho cảnh bài học.
11. **Chuẩn hoá nội dung tiếng Việt**: registry viết tiếng Anh, nhãn/ví dụ/placeholder
    đều tiếng Anh; phải thay toàn bộ copy, nhãn trục, lỗi mẫu, terminal prompt
    trước khi render. Chưa có block nào có sẵn nội dung tiếng Việt.

## 3. Lệnh lấy và dùng asset

Các lệnh dưới đây giữ đúng cú pháp trong skill docs. Chạy từ thư mục project
HyperFrames; `REPO` là gốc repo `code-ladder`:

```sh
REPO="$(git rev-parse --show-toplevel)"; REPO="${REPO%/video-engine}"
HF="node $REPO/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
```

### 3.1 Tìm và cài block/component

```sh
# Tìm theo ý định, phải viết tiếng Anh
$HF catalog --query "reveal a headline one line at a time" --json
$HF catalog --query "animated bar chart" --type block --json

# Lọc theo tag
$HF catalog --tag transition --json
$HF catalog --tag caption-style --json
$HF catalog --tag code --json
$HF catalog --tag data --json

# Cài một item; lệnh in ra file đã ghi và snippet mount
$HF add data-chart --json
$HF add caption-pill-karaoke --json

# Cài kèm biến cho một mount
$HF add data-chart --vars '{"title":"Số request mỗi giây"}' --json
```

`catalog` tìm local/offline từ cache. `--on-device` xếp hạng theo nghĩa sau khi
tải model ~33 MB; chỉ dùng khi người dùng đồng ý. `add <tag>` cài mọi block có
tag đó; `add` cần mạng. Nếu không có item phù hợp, báo gap bằng:

```sh
$HF feedback --search-miss --wanted "<move you needed>" --tier <tier>
```

Vị trí cài mặc định:

- Block: `compositions/<name>.html`
- Component: `compositions/components/<name>.html`
- Có thể đổi qua `hyperframes.json#paths.blocks` và
  `hyperframes.json#paths.components`.

### 3.2 Gắn block vào cảnh

Block có timeline riêng; runtime tự seek theo `data-start` của host. Dùng snippet
`add` in ra, tối thiểu:

```html
<div
  data-composition-id="data-chart"
  data-composition-src="compositions/data-chart.html"
  data-start="2"
  data-duration="15"
  data-track-index="1"
  data-width="1920"
  data-height="1080"
></div>
```

Các attribute bắt buộc: `data-composition-src`, `data-composition-id` (khớp id
bên trong block), `data-start`, `data-duration`, `data-track-index`, `data-width`,
`data-height`. Muốn đặt block vào một vùng, thêm CSS `position: absolute` và
`width`/`height` trên host.

### 3.3 Dùng component

```sh
$HF add grain-overlay --json
```

Mở file vừa cài, đọc comment header, rồi chép HTML vào cảnh, CSS vào `<style>`,
JS vào `<script>` trước timeline; nếu component có timeline call thì chép vào
GSAP timeline của cảnh. Component nhận kích thước và duration của host.

### 3.4 Dùng frame preset và brand

```sh
# Chép spec look vào gốc project HyperFrames
cp "$REPO/.claude/skills/hyperframes/assets/frame-presets/code-editorial/FRAME.md" \
  ./frame.md
```

`look.md` quy định: đọc `frame.md`/`design.md`/`DESIGN.md` đầu tiên ở gốc
project; frontmatter (`colors`, `typography`, `spacing`, `components`) là chuẩn.
`caption-skin.html` và `frame-showcase.html` chỉ là reference code, không mount
trực tiếp. Font preset thiếu tiếng Việt; dùng font trong
`video-engine/brand/fonts/` và khai báo `@font-face` trong file dùng font.

### 3.5 Media: ảnh, icon, logo, SFX, BGM

```sh
# Kiểm tra đăng nhập và công cụ
$HF auth status
$HF auth login
heygen update
$HF media-use resolve --doctor

# Resolve asset
$HF media-use resolve --type image --intent "gradient tech background" --project .
$HF media-use resolve --type icon --intent "rocket" --project .
$HF media-use resolve --type logo --entity linkedin --intent "LinkedIn logo" --project .
$HF media-use resolve --type sfx --intent "whoosh" --project .
$HF media-use resolve --type bgm --intent "upbeat tech launch" --project .

# Chỉ dùng cache/local, không gọi mạng
$HF media-use resolve --type sfx --intent "whoosh" --project . --local-only

# Liệt kê asset tái dùng trước khi resolve
$HF media-use resolve --type bgm --intent "upbeat tech launch" --candidates --project .

# Tạo media mới bằng HeyGen (tốn credits)
$HF media-use generate --type image --prompt "clean tech background, no text" --out assets/plate.png --plan
```

`resolve` in ra một dòng `resolved <id> → <path> (<type>, <metadata>)`. Ảnh/icon
HeyGen cần đăng nhập HyperFrames và `heygen` CLI ≥0.3.0; logo dùng theSVG →
GitHub avatar → favicon; SFX/BGM dùng HeyGen nếu đã đăng nhập, sau đó fallback.

### 3.6 Audio engine: voice + BGM + SFX

```sh
node "$REPO/.claude/skills/media-use/audio/scripts/audio.mjs" \
  --request ./audio_request.json --out ./audio_meta.json

# Chạy một phần và merge vào audio_meta.json đã có
node "$REPO/.claude/skills/media-use/audio/scripts/audio.mjs" \
  --request ./audio_request.json --out ./audio_meta.json --only sfx

# Nếu BGM sinh nền (bgm_pending: true), chờ trước khi dựng cảnh
node "$REPO/.claude/skills/media-use/audio/scripts/wait-bgm.mjs" \
  --audio-meta ./audio_meta.json --hyperframes .
```

`audio_request.json` tối thiểu:

```json
{
  "lang": "vi",
  "lines": [
    { "id": "01", "text": "Xin chào các bạn.", "sfx": ["whoosh"] }
  ],
  "bgm": { "mode": "retrieve", "query": "calm tech underscore" }
}
```

`audio_meta.json` trả `voices[].words[]`, `sfx[]`, `bgm`, `total_duration_s`.
Nếu `bgm_pending: true`, chạy `wait-bgm.mjs`; file trạng thái là `bgm_status.json`.

### 3.7 TTS và phụ đề tiếng Việt

```sh
# VieNeu-TTS của repo, chạy trong voice/
cd voice
uv run python tts.py --list-voices
uv run python tts.py ../tracks/java/L0-beginner/000-what-is-java/video/assets/voice-youtube.txt \
  ../tracks/java/L0-beginner/000-what-is-java/video/assets/voice-youtube.wav

# Kokoro local của HyperFrames
$HF tts "Xin chào các bạn" -o narration.wav

# HeyGen TTS + word timestamps
node "$REPO/.claude/skills/media-use/audio/scripts/heygen-tts.mjs" script.txt \
  -o narration.wav --words narration.words.json

# Transcribe tiếng Việt: không dùng small.en
$HF transcribe video/assets/voice-youtube.wav --model small --language vi --json
```

`transcribe` ghi `assets/transcript.json` và ghi đè ở lần chạy sau; `--to srt`
hoặc `--to vtt` ghi sidecar. Phụ đề lấy chữ từ kịch bản, chỉ lấy mốc thời gian từ
transcript; kiểm `U+FFFD` phải bằng 0.

### 3.8 Kiểm tra sau khi ghép

```sh
$HF lint
$HF check --json
$HF snapshot
$HF beats --json
$HF audio <video> --json
$HF normalize-audio --lufs=-16 --write
```

`check --json` là cổng chính (lint, runtime, layout, contrast); `snapshot` ghi
PNG vào `.hyperframes/artifacts/snapshots/` để xem cảnh; `beats --json` lấy lưới
nhịp cho block sync; `audio <video> --json` kiểm âm thanh và loudness;
`normalize-audio` chuẩn hoá âm lượng.
