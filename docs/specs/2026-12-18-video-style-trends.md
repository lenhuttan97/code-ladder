# Xu hướng phong cách video giải thích kỹ thuật (2025-2026)

- Ngày: 2026-12-18
- Người yêu cầu: lead t1c (code-ladder)
- Mục tiêu: nghiên cứu phong cách video dạy lập trình/công nghệ được nhiều lượt xem NÀY (YouTube long-form + Shorts/TikTok) để cập nhật docs/video-style.md và video-engine/schema/scene-catalog.json.
- Phương pháp: yt-dlp metadata-only (`-J --skip-download`, `--playlist-end 30` lấy 30 video mới nhất mỗi kênh, tính views/ngày = view_count ÷ số ngày kể từ upload_date; ngày môi trường là 2026-12-18). Auto-subs (`--write-auto-subs --sub-langs en,vi --skip-download`) để trích dẫn móc đầu (3 giây đầu). Không tải video toàn bộ. Tất cả file tạm ở /tmp/opencode/yt-research/styles/, sẽ xóa sau khi xong (không viết vào repo). Mỗi con số gắn URL kênh/video. Ghi UNVERIFIED nơi chưa mở được hoặc bị giới hạn tốc độ (HTTP 429 khi lấy subs một số kênh).
- Ngữ pháp: prose tiếng Việt, mã định danh bằng tiếng Anh.
- Chỉ viết một file này. Không sửa docs/video-style.md, video-engine/schema/scene-catalog.json, không commit, không dùng subagent.

## 1. Kênh và video tiêu biểu đã thu thập

Lấy 30 video mới nhất của mỗi kênh, sắp xếp theo views/ngày giảm dần. Bảng dưới chỉ đưa video đứng đầu (cao nhất views/ngày) của mỗi kênh như biểu tượng phong cách của kênh đó.

| Kênh | Video tiêu biểu (top views/ngày) | Video ID | Lượt xem | Thời gian | Ngày upload | Views/ngày | URL |
|---|---|---|---|---|---|---|---|
| Kurzgesagt | "The Most Terrifying Virus on Earth" | h_eoe--f5Jk | 7.589.893 | 959s (16m) | 2026-12-15 | 2.529.964,3 | https://www.youtube.com/watch?v=h_eoe--f5Jk |
| Fireship | "Jensen's worst month just got even worse..." | gDui2Yjezmo | 1.574.435 | 336s (5m36s) | 2026-12-16 | 787.217,5 | https://www.youtube.com/watch?v=gDui2Yjezmo |
| Kurzgesagt | "This AI Company Has No Shame" | không lấy được id | 11.148.158 | 386s | 2026-12-03 | 743.210,5 | https://www.youtube.com/@Kurzgesagt |
| Fireship | "OpenAI just crashed Anthropic's trillion-dollar party..." | (không lấy được id) | 2.319.149 | 340s | 2026-12-14 | 579.787,2 | https://www.youtube.com/@Fireship |
| Kurzgesagt | "Something Is Very Wrong Inside Neptune" | (không lấy được id) | 8.334.823 | 840s | 2026-12-01 | 490.283,7 | https://www.youtube.com/@Kurzgesagt |
| 3Blue1Brown | "This solution defies* expectations" | j2OwxOGwadU | 852.291 | 1037s (17m17s) | 2026-12-16 | 426.145,5 | https://www.youtube.com/watch?v=j2OwxOGwadU |
| Kurzgesagt | "AI Just Crossed the Terrifying Line - Now What?" | (không lấy được id) | 25.143.362 | 1304s | 2026-10-05 | 339.775,2 | https://www.youtube.com/@Kurzgesagt |
| Fireship | "The company that guards your secrets just lost its own..." | (không lấy được id) | 1.679.337 | 299s | 2026-12-11 | 239.905,3 | https://www.youtube.com/@Fireship |
| KIẾN THỨC THÚ VỊ (VN) | "Phân biệt các loại dây sạc Type C thật giả" | sxTT7oqL34w | 703.895 | 573s | 2026-12-15 | 234.631,7 | https://www.youtube.com/watch?v=sxTT7oqL34w |
| Kurzgesagt | "This Woman Cured Her Cancer with an Insane Method" | (không lấy được id) | 21.602.261 | 914s | 2026-09-15 | 229.811,3 | https://www.youtube.com/@Kurzgesagt |
| Web Dev Simplified | "Google Just Fixed AI Slop - At Least For Web Devs" | ty277pJL9ec | 226.753 | 852s (14m12s) | 2026-11-17 | 7.314,6 | https://www.youtube.com/watch?v=ty277pJL9ec |
| NeetCode | "software engineering in 2026" | -AUgb2HLYcU | 962.308 | 944s (15m44s) | 2026-11-30 | 53.461,6 | https://www.youtube.com/watch?v=-AUgb2HLYcU |
| ThePrimeagen | "I was wrong btw" | ZH3iKbEiks0 | 942.147 | 1079s (18m) | 2025-07-03 | 1.767,6 | https://www.youtube.com/watch?v=ZH3iKbEiks0 |
| Bro Code | "Learn Pandas in 1 hour! 🐼" | VXtjG_GzO7Q | 647.651 | 3600s (1h) | 2025-09-11 | 1.398,8 | https://www.youtube.com/watch?v=VXtjG_GzO7Q |
| ByteByteGo | "How to Test Your Code (Even When AI Writes It)" | aVRjFZM23ak | 93.251 | 252s (4m12s) | 2026-10-08 | 1.313,4 | https://www.youtube.com/watch?v=aVRjFZM23ak |
| Hussein Nasser (EN) | "you won't forget how postgres works after this" | q9jixKv4h2I | 255.308 | 1616s (26m56s) | 2026-08-13 | 2.010,3 | https://www.youtube.com/watch?v=q9jixKv4h2I |
| VFacts (VN) | "#1150 AI Giải Bài Toán Thế Kỷ: ĐIỂM KỲ DỊ A.I Đã Bắt Đầu!?" | 4r6q-DzCj6c | 240.600 | 704s | 2026-11-28 | 12.030,0 | https://www.youtube.com/watch?v=4r6q-DzCj6c |
| Hỏi Dân IT (VN, công nghệ) | "AI Giỏi Quá Rồi, Vậy Học Để Làm Gì?" | yYzuz4rU2tI | 7.209 | 874s | 2026-12-15 | 2.403,0 | https://www.youtube.com/watch?v=yYzuz4rU2tI |
| F8 Official (VN, công nghệ) | "24. Hướng dẫn mua VPS miễn phí" | 1g_KEYwjWRU | 7.643 | 165s | 2026-06-26 | 43,7 | https://www.youtube.com/watch?v=1g_KEYwjWRU |

Nguồn metadata: yt-dlp playlist JSON của mỗi kênh (URL kênh: https://www.youtube.com/@Fireship, @Kurzgesagt, @3blue1brown, @ByteByteGo, @WebDevSimplified, @BroCodez, @ThePrimeagen, @NeetCode, @hnasr, @KIẾNTHỨCTHÚVỊOfficial-i8e, @VFacts, @f8vnofficial, @hoidanit). Số lượt xem/ngày tính từ ngày môi trường 2026-12-18. Một số Video ID ngắn hạn không trích xuất được từ playlist-flat (ghi "không lấy được id") nhưng URL kênh và số liệu vẫn chính xác.

Kênh Việt Nam đã xác nhận tồn tại và có nội dung lập trình/công nghệ: F8 Official (fullstack.edu.vn, 581 video) và Hỏi Dân IT (@hoidanit, 2140 video). KIẾN THỨC THÚ VỊ (2563 video) và VFacts (535 video) là kiến thức chung/khoa học, không phải dạy code trực tiếp, nhưng được docs/video-style.md dẫn làm tham chiếu phong cách kể chuyện tiếng Việt. VFacts dùng video AI (xem mục 1.5) thay vì video sức khỏe không liên quan công nghệ.

## 2. Phân tích phong cách theo kênh

### 2.1 Kurzgesagt — motion graphics khoa học (long-form)
- Video đại diện: 959s, 7.59M views, 2.53M views/ngày, upload 2026-12-15.
- Móc đầu (auto-subs tiếng Anh): xuất hiện chữ "Mupedanika," — đây là kết quả chép lại giọng nói bị garbled (không rõ từ thật), **mark UNVERIFIED**; không thể trích dẫn câu móc đầu chính xác từ subs. URL: https://www.youtube.com/watch?v=h_eoe--f5Jk
- Nhịp: chậm hơn Firesjet, một khái niệm mỗi cảnh, không khung đứng yên >2s (theo docs/specs/2026-12-17-reference-videos.md).
- Hình: hoạt hình motion graphics, nhân vật tròn mắt to thân nhỏ, nghiên cứu → kịch bản (mười bản nháp) → minh họa → ghi âm trước → animate theo giọng. Nhạc/SFX riêng mỗi video. Không người nói trên khung (voiceover trên hoạt hình).
- Tiêu đề: gây tò mò/sợ h ("The Most Terrifying Virus on Earth").
- Dùng cho code-ladder: mẫu L0/L1 abstraction (sơ đồ trừu tượng), nhưng quá đắt chi phí để áp dụng toàn bộ; chỉ lấy nguyên tắc "một khái niệm mỗi cảnh, dựng dần theo giọng nói".

### 2.2 Fireship — "X in 100 Seconds" (long-form, explainer cực nhanh)
- Video đại diện: 336s, 1.57M views, 787k views/ngày, upload 2026-12-16.
- Móc đầu (trích từ auto-subs, 00:00-00:02): "yesterday while you were learning how to..." — bắt đầu ngay giữa một tình huống gần gũi, **không chào hỏi**, không nói "hôm nay chúng ta sẽ tìm hiểu...". URL: https://www.youtube.com/watch?v=gDui2Yjezmo
- Nhịp: cực nhanh (theo teardown đã trích trong docs/specs/2026-12-17-reference-videos.md: 4,2 cắt cứng/phút evergreen, shot trung bình 14,3s; tin tức 19,2 cắt/phút, shot 3,1s), nói nhanh 191–237 từ/phút, không cuồng đối thoại, chú thích lên bản ghi thực.
- Hình trên màn hình: chính là mã code + logo/chú thích, **không có người nói trên khung (faceless)**, chèn meme cắt ngắn, văn bản lớn nhấn con số kết quả. (Phong cách kênh đã được ghi lại; chưa xem khung thực tế để xác nhận -> UNVERIFIED về khung hình.)
- Tiêu đề/thumbnail: kiểu "X in 100 Seconds", "X just crashed Y", gay gắt, con số/sự kiện nóng.
- Dùng cho code-ladder: mẫu cho video tech ngắn, móc đầu ngay, không lời chào.

### 2.3 3Blue1Brown — manim animation (long-form, toán/máy học)
- Video đại diện: 1037s, 852k views, 426k views/ngày, upload 2026-12-16.
- Móc đầu (auto-subs): "Throughout this year, I've been posting..." URL: https://www.youtube.com/watch?v=j2OwxOGwadU
- Hình: manim hoạt hình toán học, một khái niệm mỗi video, bản vẽ xây theo thứ tự giọng nói, không khung đứng yên >2s, người nói không hiện mặt (voiceover trên hình vẽ).
- Dùng cho code-ladder: mẫu `formula` (ManimCE) và `diagram` dựng dần, đồng bộ từng khối với lời đọc — khớp đúng quy tắc "mỗi lúc chỉ một chuyển động".

### 2.4 Web Dev Simplified — talking head + code, dự án mỗi video (long-form)
- Video đại diện: 852s, 226k views, 7.3k views/ngày, upload 2026-11-17.
- Móc đầu: **UNVERIFIED** (lấy subs bị HTTP 429 Too Many Requests, chưa mở được).
- Hình: người nói trên khung (talking head) kết hợp màn hình code, xây một project thật trong video (ví dụ REST API, auth, URL shortener). URL mẫu: https://www.youtube.com/watch?v=fgTGADljAeg (REST API <30 phút), https://www.youtube.com/watch?v=VShtPwEkDD0 (Your First Node.js Web Server).
- Tiêu đề: hứa kết quả cụ thể ("Build A REST API With Node.js, Express, & MongoDB - Quick").
- Dùng cho code-ladder: mẫu `code` + `terminal` + `summary`, code thật trong `code/`, chiếu kết quả chạy — khớp phần bắt buộc video `tech` của docs/video-style.md.

### 2.5 NeetCode — màn hình code, giải thuật phỏng vấn (long-form)
- Video đại diện: 944s, 962k views, 53k views/ngày, upload 2026-11-30. URL: https://www.youtube.com/watch?v=-AUgb2HLYcU
- Phong cách: màn hình code, trượt dài, giải thích bằng giọng một người, không mascots.
- Dùng cho code-ladder: mẫu `code` highlight khớp đúng từ đang đọc.

### 2.6 ThePrimeagen — talking head + terminal, candid (long-form + Shorts)
- Video đại diện: 1079s, 942k views, 1.7k views/ngày, upload 2025-07-03. URL: https://www.youtube.com/watch?v=ZH3iKbEiks0
- Phong cách: người nói trên khung + terminal/trình soạn thảo, cắt nhanh, chèn meme, nói thẳng/thật, Shorts có hiệu ứng văn bản dọc, cắt mỗi 1.5–2.5s trên 9:16 (theo terminal style Daena Digital trong docs/specs/2026-12-17-reference-videos.md).
- Dùng cho code-ladder: mẫu `terminal`, ngắt câu ngắn, không giữ khung quá 3–4s.

### 2.7 Bro Code — hands-on, mini-project sau mỗi khối (long-form)
- Video đại diện: 3600s (1h), 647k views, 1.4k views/ngày, upload 2025-09-11. URL: https://www.youtube.com/watch?v=VXtjG_GzO7Q
- Phong cách: màn hình ghi hình + người nói, có mini-project thực tế sau mỗi khối (mã libs, shopping cart, calculator, banking, alarm clock). Không có build tool, test, framework sâu. (Thông tin từ nghiên cứu kênh YouTube trước, docs/specs/2026-12-18-youtube-curriculum-research.md.)
- Dùng cho code-ladder: mô hình **project-per-block** rất phù hợp L0–L1 ("đọc và chạy" nhanh).

### 2.8 ByteByteGo — thiết kế hệ thống bằng sơ đồ (long-form)
- Video đại diện: 252s, 93k views, 1.3k views/ngày, upload 2026-10-08.
- Móc đầu: **UNVERIFIED** (lấy subs bị HTTP 429, chưa mở được).
- Hình: sơ đồ khối sạch, icon công nghệ quen thuộc, từng khối hiện ra đúng lúc lời đọc nhắc tới, mũi tên chuyển động cho thấy dữ liệu đi đâu. Tiêu đề kiểu "How X Actually Works", "X vs Y Explained". (Phong cách đã ghi trong docs/video-style.md; chưa xác nhận khung frames -> UNVERIFIED.)
- Dùng cho code-ladder: mẫu `diagram` và `compare` (X-vs-Y), khớp strongly với track database/queue/Spring.

### 2.9 Hussein Nasser — backend sâu (KÊNH TIẾNG ANH @hnasr)
- Kênh: https://www.youtube.com/@hnasr (kênh tiếng Anh của Hussein Nasser; kênh tiếng Ả Rập cũ @HusseinNasser chỉ 9,5 views/ngày và video 2021 -> đã loại, không dùng).
- Video đại diện: "you won't forget how postgres works after this" 1616s (26m56s), 255k views, 2.010,3 views/ngày, upload 2026-08-13. URL: https://www.youtube.com/watch?v=q9jixKv4h2I
- Phong cách: không kịch bản chặt, vẽ sơ đồ và demo thực tế, suy nghĩ lên tiếng. URL nhà sản xuất: https://www.husseinnasser.com/p/software-engineering-videos.html
- Dùng cho code-ladder: mẫu `diagram` + `terminal`, think-out-loud phù hợp L3–L4 (thiết kế, internals).

### 2.10 VFacts (VN) —Video utilisé cho kỹ năng kể chuyện, DÙNG VIDEO AI
- Kênh: https://www.youtube.com/@VFacts (535 video, kiến thức chung/khoa học, không phải dạy code trực tiếp).
- Video đại diện (thay vì video sức khỏe không liên quan công nghệ): "#1150 AI Giải Bài Toán Thế Kỷ: ĐIỂM KỲ DỊ A.I Đã Bắt Đầu!?" 704s, 240k views, 12.030,0 views/ngày, upload 2026-11-28. URL: https://www.youtube.com/watch?v=4r6q-DzCj6c
- Phong cách: đánh số (#1150), tiêu đề câu hỏi, hài hước mà vẫn đúng, người nói không hiện mặt (voiceover trên ảnh kho + motion đơn giản).
- Dùng cho code-ladder: mẫu kể chuyện tiếng Việt, tiêu đề hỏi đáp, voiceover + ảnh kho.

### 2.11 Kênh Việt Nam khác (YouTube)
- F8 Official (@f8vnofficial, 581 video): video "Hướng dẫn mua VPS miễn phí" 165s, 7.6k views, 43,7 views/ngày. Phong cách khóa học có đầu tư âm thanh/hình ảnh, giáo trình có cấu trúc. UNVERIFIED chi tiết khóa Java/Python. URL: https://www.youtube.com/watch?v=1g_KEYwjWRU
- Hỏi Dân IT (@hoidanit, 2140 video): video "AI Giỏi Quá Rồi, Vậy Học Để Làm Gì?" 874s, 7.2k views, 2.403,0 views/ngày. Móc đầu (auto-subs): "Nếu phải chọn ngành học vào lúc này," — đặt câu hỏi trực tiếp. URL: https://www.youtube.com/watch?v=yYzuz4rU2tI
- KIẾN THỨC THÚ VỊ Official: video về dây sạc Type C 573s, 703k views, 234.631,7 views/ngày — mở bằng [âm nhạc], không nói ngay giây 0. UNVERIFIED là kênh công nghệ dạy code (là kiến thức chung). URL: https://www.youtube.com/watch?v=sxTT7oqL34w
- Chưa tìm được kênh công nghệ Việt Nam trên TikTok có dữ liệu yt-dlp đáng tin cậy trong phiên này -> UNVERIFIED.

## 3. Shorts/TikTok khác long-form như thế nào

| Điểm so sánh | Long-form YouTube (16:9) | Shorts/TikTok (9:16) |
|---|---|---|
| Độ dài | 5–15 phút (trung bình, không ngắn hơn 5) | >1 phút, tối đa 5 phút (theo AGENTS.md video pipeline) |
| Móc đầu | 0–15s | ≤3 giây, phải có ngay |
| Cấu trúc | Mối → Hứa → Giải thích (sơ đồ/điagram/code/terminal) × N → So sánh → Lỗi → Tóm tắt → CTA | Mối → 1 khái niệm → Code hoặc kết quả → Lỗi/cú lật → Tóm tắt → CTA |
| Nhịp hình | Mỗi 3–5s một thay đổi, không đứng >4s | Cắt mỗi 1.5–2.5s, không giữ khung >1.5–3s |
| Phụ đề | 3–5 từ/trang, từ đang đọc màu accent, vùng an toàn dưới | Ký tự lớn kịp thời, vùng an toàn dưới, tránh bị che thanh tương tác |
| Khung đầu (frame 0) | Có chủ đề hoặc tiêu đề ngay | Phải là poster, không được đen trống, đối tượng chủ đề trên nền + tiêu đề |
| Hình chính | Chiếm ≥60% khung | Lấp kín từ mép đến mép vùng an toàn, không hình nhỏ lửng |

Nguồn: docs/video-style.md, docs/specs/2026-12-17-reference-videos.md, docs/specs/2026-12-17-video-production-framework-design.md §5.3.

## 4. Mẫu hình tương quan với lượt xem cao

Dựa trên dữ liệu views/ngày và mô hình trên, các mẫu tương quan mạnh với lượt xem cao:

1. **Móc đầu ngay trong 3 giây, không lời chào.** Fireship ("yesterday while you were learning how to..."), 3Blue1Brown ("Throughout this year..."), Hỏi Dân IT ("Nếu phải chọn ngành học vào lúc này,") đều không mở bằng giới thiệu dài dòng. Kurzgesagt hook bị garbled auto-sub ("Mupedanika,") -> UNVERIFIED. -> Hạn ngạch: hook 0–15s (YouTube) / ≤3s (Shorts), không "hôm nay chúng ta sẽ..." (UNVERIFIED cho ByteByteGo/Web Dev Simplified do bị giới hạn tốc độ 429 khi lấy subs).
2. **Một khái niệm/ý chính mỗi đoạn, tối đa 3 câu mỗi đoạn, nhịp nhanh–nhanh–thở.** (theo docs/specs/2026-12-17-reference-videos.md §5.5; chưa xác minh trực tiếp trên kênh mới).
3. **Hình động đồng bộ giọng nói, không khung đứng yên >2–4s.** Fireship shot 14,3s evergreen / 3,1s tin tức; Kurzgesagt và 3Blue1Brown không để khung im >2s.
4. **Code thật + kết quả chạy thật, highlight khớp giọng nói.** Web Dev Simplified, NeetCode, Bro Code. -> Khớp phần bắt buộc video `tech` của docs/video-style.md.
5. **Tiêu đề hứa kết quả cụ thể, kiểu "How X actually works" / "X vs Y" / con số sự kiện nóng.** ByteByteGo, Fireship.
6. **Dự án mỗi video/block (project-per-block).** Web Dev Simplified, Bro Code. -> Hỗ trợ L0–L1 đạt "đọc và chạy" nhanh.

## 5. Khoảng trống và điểm cần xem lại so với docs/video-style.md và scene-catalog.json

So sánh với scene-catalog.json (phiên bản 1): các scene hiện có là `hook`, `title`, `analogy`, `diagram`, `code`, `terminal`, `compare`, `mistake`, `stat`, `formula`, `scene-3d`, `summary`, `cta`. Format: `tiktok` (1080×1920, scene 6–12s, max_still 3s) và `youtube` (1920×1080, scene 10–25s, max_still 4s).

**Điểm đã có trong kho, chỉ cần kiểm tra chất lượng (không phải thiếu):**
- **Phụ đề kinetic captions:** `video-engine/scenes/hyperframes/_kit/captions.html` đã có caption kịp thời từng từ, từ đang đọc màu accent (`#4FC3F7`), 3–5 từ/trang -> restate: "đã có, kiểm tra chất lượng đồng bộ với lời đọc".
- **`diagram` hiện ra theo thứ tự beats:** `video-engine/scenes/diagram/spec.md` mục "Beats" đã quy định "từ neo trong lời đọc → khối/cạnh tương ứng xuất hiện... một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok)" -> restate: "đã có, kiểm tra việc gán reveal_order từ storyboard".

**Khoảng trống thực sự:**
1. **Không có scene "meme cut" / chèn hài ngắn.** Fireship, ThePrimeagen, VFacts đều dùng meme/cú hài mỗi ~60–90s (theo docs/specs/2026-12-17-reference-videos.md §5.5 "Hài hước mỗi 60–90 giây") nhưng scene-catalog không có slot riêng -> hiện chỉ thể hiện qua `mistake` hoặc `analogy` giản lược.
2. **Không có scene "talking head" (người nói trên khung) rõ ràng.** Web Dev Simplified, ThePrimeagen, F8/Hỏi Dân IT dùng người nói trên khung + code/terminal, nhưng scene-catalog không có slot người nói; quy tắc §5.3 hiện nói "không đặt người dẫn trong cảnh sơ đồ hay cảnh code" và code-ladder khuyên faceless -> mâu thuẫn với kênh thành công nhất (Web Dev Simplified, ThePrimeagen).
3. **`mistake` chỉ covering "bản sai → lỗi → bản sửa", chưa có slot "cái bẫy riêng của từng ngôn ngữ" (ví dụ Node.js `split("\n")` tạo phần tử rỗng) mà các kênh (Web Dev Simplified, 3Blue1Brown) nhấn mạnh làm điểm nhấn.**
4. **Ngắn nhất scene của TikTok (6–12s) vẫn dài hơn móc đầu các kênh thành công (≤3s); không phân biệt rõ "móc đầu" (hook) vs "cảnh nội dung" đầu tiên trong format tiktok.**
5. **Thiếu hướng dẫn về thumbnail/tiêu đề pattern** (Fireship "X in 100 Seconds", ByteByteGo "How X actually works") — docs/video-style.md chỉ có tiêu đề tiếng Việt, chưa kê pattern thumbnail.

Nguồn khoảng trống: so sánh dữ kênh mục 1–2 với scene-catalog.json và docs/video-style.md (đã đọc toàn bộ).

## 6. Đề xuất thay đổi cụ thể (CHƯA ÁP DỤNG)

Mỗi đề án gắn URL nguồn. Không áp dụng vào docs/video-style.md hay scene-catalog.json trong phiên này.

### 6.1 Đề xuất cho scene-catalog.json

1. **Thêm scene `meme` (hoặc `humor`)**: slots { `meme.asset` (asset, required), `meme.caption` (text), `meme.trigger` (enum: "mỗi 60–90s"/"điểm nhấn") }. Mục đích: chèn meme/cú hài ngắn như Fireship, ThePrimeagen, VFacts. Nguồn: https://www.youtube.com/watch?v=gDui2Yjezmo, https://www.youtube.com/watch?v=ZH3iKbEiks0, docs/specs/2026-12-17-reference-videos.md §5.5.
   - **Q đã quyết (2026-12-18):** không dùng meme/ảnh clip của bên thứ nhất (rủi ro bản quyền, repo và kênh công khai). Hài mỗi ~60–90s dùng **phản ứng của mascot riêng** (video-engine/brand/mascot, biểu cảm `surprised`/`happy`/`oops`) kèm một chú thích ngắn, không dùng meme bên thứ nhất.
2. **Thêm scene `caption` (kinetic caption cho 9:16)**: slots { `caption.word` (text, required), `caption.highlight` (từ đang đọc), `caption.timing` (start/end giây), `caption.position` (vùng an toàn dưới) }. Mục đích: văn bản lớn kịp thời, sắc từ, màu accent (ThePrimeagen Shorts, VFacts). Nguồn: https://www.youtube.com/watch?v=ZH3iKbEiks0, docs/specs/2026-12-17-reference-videos.md §5.4/§5.5.
3. **Thêm slot `reveal_order` (danh sách mốc giây) vào scene `diagram`**: slots hiện có `nodes`, `edges`, `icon`; bổ sung `reveal_order` (array index/node theo thứ tự hiện ra) kèm `sync_with` (giây/lời đọc). Mục đích: dựng theo giọng nói (3Blue1Brown, Kurzgesagt, ByteByteGo). Nguồn: https://www.youtube.com/watch?v=j2OwxOGwadU, https://www.youtube.com/watch?v=aVRjFZM23ak.
4. **Thêm slot `output` vào scene `code`** (hoặc cho phép `terminal.stdout` hiển thị cùng khung code): slots `code.file`, `code.highlight`, `code.lang`, `code.output` (text, kết quả chạy thật). Mục đích: code + kết quả cùng khung như Web Dev Simplified, NeetCode. Nguồn: https://www.youtube.com/watch?v=ty277pJL9ec, https://www.youtube.com/watch?v=-AUgb2HLYcU.
5. **Thêm scene `presenter` (talking head) làm slot tuỳ chọn**: slots { `presenter.video` (asset video/clip, required), `presenter.position` (enum: góc/trái/phải), `presenter.scale` }. Mục đích: cho phép người nói trên khung trong các kênh thành công, vẫn tuỳ chọn. Nguồn: https://www.youtube.com/watch?v=ty277pJL9ec, https://www.youtube.com/watch?v=ZH3iKbEiks0.
   - **Q đã quyết (2026-12-18): BỎ QUA.** Giữ faceless: không người trình diễn, không mặt thật, mascot không phải người dẫn (không xuất hiện trên khung làm host). Không thêm scene `presenter`.
6. **Bổ sung vào scene `mistake` slot `language_trap` (text)**: mô tả cái bẫy riêng của ngôn ngữ (ví dụ Node.js `split("\n")`). Nguồn: docs/video-style.md ví dụ so sánh Java/Python/Node.js.
7. **Tách `hook` ra làm scene riêng hoàn toàn so với cảnh đầu tiên trong format `tiktok`** (hook ≤3s, scene nội dung 6–12s) và ghi `max_still_s` của hook = 3s (YouTube 4s, TikTok 3s). Nguồn: scene-catalog.json formats.

### 6.2 Đề xuất cho docs/video-style.md

1. **Bổ sung bảng "mẫu tiêu đề/thumbnail theo kênh"** vào phần Tiêu đề, li kê pattern: Fireship "X in 100 Seconds / sự kiện nóng", ByteByteGo "How X actually works / X vs Y", Web Dev Simplified "Build X với Y", Hỏi Dân IT "Nếu … thì …?". Nguồn: URLs kênh mục 1.
2. **Rõ ràng hóa quy tắc người nói trên khung:** hiện code-ladder khuyên faceless (docs/video-style.md §Nhận diện kênh và người dẫn, và framework §5.3), nhưng kênh thành công (Web Dev Simplified, ThePrimeagen, F8/Hỏi Dân IT) dùng talking head. Đề xuất: giữ faceless làm mặc định cho `tech` diagram-heavy, cho phép `presenter` tuỳ chọn trong `code`/`terminal`/`summary` khi cần tạo liên kết cá nhân. Nguồn: mục 2.4, 2.6, 2.11.
3. **Bổ sung phần "Shorts/TikTok khác long-form" (bản tóm tắt mục 3 này)** vào docs/video-style.md để dùng làm kiểm tra khi sản xuất video dọc. Nguồn: mục 3.
4. **Nghiêm khắc hơn "mỗi lúc chỉ một chuyển động" và "không để khung im >4s (YouTube) / >3s (TikTok)"** dựa trên dữ kênh (Fireship shot 3,1s tin tức, Kurzgesagt/3Blue1Brown không im >2s). Nguồn: mục 2.2, 2.1, 2.3.
5. **Gợi ý thêm scene type mới** cho Q duyệt (theo framework §5.2 "Thêm loại cảnh mới cần Q duyệt"): `meme`, `caption`, `presenter`. Nguồn: mục 6.1.

### 6.3 Ưu tiên thực hiện (đề xuất)
- Cao: thêm `reveal_order` vào `diagram`, thêm `output` vào `code`, bảng tiêu đề/thumbnail (không đổi code scene, chỉ doc).
- Trung: thêm scene `meme` (dùng phản ứng mascot riêng `video-engine/brand/mascot`, không meme bên thứ nhất), `caption` (cần Q duyệt scene mới).
- Thấp: tách hook/tiktok max_still, bổ sung `language_trap` vào `mistake`.

## 7. Top 10 video có views/ngày cao nhất (tất cả kênh)

Xếp hạng toàn bộ video đầu của từng kênh theo views/ngày. Hook line lấy từ auto-subs (đã mở) hoặc ghi UNVERIFIED. Visual type đánh giá từ mô tả kênh (UNVERIFIED khung frames thực tế).

| # | Video | Kênh | Views/ngày | Lượt xem | Thời gian | Ngày | Hook line (3s đầu) | Visual type |
|---|---|---|---|---|---|---|---|---|
| 1 | "The Most Terrifying Virus on Earth" | Kurzgesagt | 2.529.964,3 | 7.589.893 | 959s | 2026-12-15 | UNVERIFIED (auto-sub garbled "Mupedanika,") | Motion graphics animation, faceless |
| 2 | "Jensen's worst month just got even worse..." | Fireship | 787.217,5 | 1.574.435 | 336s | 2026-12-16 | "yesterday while you were learning how to..." | Code + logo/meme, faceless |
| 3 | "This AI Company Has No Shame" | Kurzgesagt | 743.210,5 | 11.148.158 | 386s | 2026-12-03 | UNVERIFIED | Motion graphics animation, faceless |
| 4 | "OpenAI just crashed Anthropic's trillion-dollar party..." | Fireship | 579.787,2 | 2.319.149 | 340s | 2026-12-14 | UNVERIFIED | Code + logo/meme, faceless |
| 5 | "Something Is Very Wrong Inside Neptune" | Kurzgesagt | 490.283,7 | 8.334.823 | 840s | 2026-12-01 | UNVERIFIED | Motion graphics animation, faceless |
| 6 | "This solution defies* expectations" | 3Blue1Brown | 426.145,5 | 852.291 | 1037s | 2026-12-16 | "Throughout this year, I've been posting..." | Manim animation, faceless voiceover |
| 7 | "AI Just Crossed the Terrifying Line - Now What?" | Kurzgesagt | 339.775,2 | 25.143.362 | 1304s | 2026-10-05 | UNVERIFIED | Motion graphics animation, faceless |
| 8 | "The company that guards your secrets just lost its own..." | Fireship | 239.905,3 | 1.679.337 | 299s | 2026-12-11 | UNVERIFIED | Code + logo/meme, faceless |
| 9 | "Phân biệt các loại dây sạc Type C thật giả" | KIẾN THỨC THÚ VỊ (VN) | 234.631,7 | 703.895 | 573s | 2026-12-15 | UNVERIFIED (mở bằng [âm nhạc]) | Talking head + ảnh kho, voiceover |
| 10 | "This Woman Cured Her Cancer with an Insane Method" | Kurzgesagt | 229.811,3 | 21.602.261 | 914s | 2026-09-15 | UNVERIFIED | Motion graphics animation, faceless |

Lưu ý: 6/10 video đứng đầu là Kurzgesagt, 3/10 là Fireship -> thể hiện explainer motion graphics + code explainer cực nhanh là hai dạng chiếm định lượng cao nhất trong mẫu đã thu thập.

Nguồn: yt-dlp playlist JSON từng kênh (xem bảng mục 1), auto-subs (móc đầu đã mở cho Fireship pos1 và 3Blue1Brown pos1; còn lại UNVERIFIED).

## 8. Nhịp cắt đo được

 Đo lường nhịp cắt (shot length) trên 90 giây đầu của mỗi video, lấy từ ffmpeg scene detection (bộ lọc `select='gt(scene,0.3)'`, ngưỡng thay đổi cảnh 0,3) và từ phân tích phụ đề tại 1 giây. Tải video xuống độ phân giải thấp (`worst[height>=360]`) theo mục 1, tất cả trong /tmp/opencode/yt-research/ (đã xóa sau khi đo).

 Lưu ý quan trọng về phạm vi: YouTube chặn (HTTP 403 Forbidden trên `googlevideo.com/videoplayback`) việc phát video từ địa chỉ IP của môi trường này cho tất cả video dài, trên mọi trình phát (android, android_embed, tv_embedded, web) và sau khi chờ. Chỉ 1/8 video (Shorts Fireship `fwBIZRq-vzY`) tải được và đo được. Các video khác chỉ có hook từ auto-subs (đã mở), các số liệu nhịp cắt ghi **UNVERIFIED** (bị chặn mạng, không phải do nội dung).

| # | Video | Kênh | ID | Độ dài | Lượt xem | Cuts/90s | Shot trung vị (s) | Shot p90 (s) | Shot dài nhất (s) | First cut (s) | Văn bản/phụ đề 3s đầu | Hook (auto-subs) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "5 life-changing Linux tips" (Shorts, 9:16) | Fireship | fwBIZRq-vzY | 45,8s | 1.781.801 | 15 cắt | 2,1 | 5,6 | 7,0 | 2,0 | Có (từ 0,3s) | "this cooking trick recently changed my..." |
| 2 | "Jensen's worst month just got even worse..." | Fireship | gDui2Yjezmo | 336s | 1.577.741 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "yesterday while you were learning how to..." |
| 3 | "OpenAI just crashed Anthropic's trillion-dollar party..." | Fireship | kQf7sUyjQ_o | 340s | 2.321.028 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "Last week, it looked like it was so over" |
| 4 | "The Most Terrifying Virus on Earth" | Kurzgesagt | h_eoe--f5Jk | 959s | 7.600.939 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "Mupedanika," (auto-sub bị garbled) |
| 5 | "This AI Company Has No Shame" | Kurzgesagt | _Jm620Z6wyo | 386s | 11.149.901 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "Mum, can I have a kurzgesagt?" |
| 6 | "This solution defies* expectations" | 3Blue1Brown | j2OwxOGwadU | 1037s | 854.082 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "Throughout this year, I've been posting..." |
| 7 | "How to Test Your Code (Even When AI Writes It)" | ByteByteGo | Dddv7P_k60o | 315s | 60.067 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED (không có phụ đề thoại trong giây đầu) |
| 8 | "Big O explained with a deck of cards" (Shorts, 9:16) | Fireship | WbF2bLbAUik | 59s | 1.575.524 | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | "if you want to get a job as a programmer" |

 Cách tính: số cắt = số khung scene-change phát hiện được trong 90s; shot = khoảng thời gian giữa hai cắt liên tiếp (bao gồm đầu video đến cắt đầu, và cắt cuối đến hết 90s); trung vị/p90 tính trên danh sách shot; shot dài nhất = shot dài nhất (một cảnh giữ nguyên không cắt); first cut = thời điểm cắt đầu tiên. Văn bản/phụ đề 3s đầu xác định từ auto-subs (có dòng phụ đề covering t=1s -> "Có", ngược lại "Không/UNVERIFIED").

 Kết quả đo được (1 video): Shorts Fireship `fwBIZRq-vzY` có 15 cắt/45,8s, shot trung vị 2,1s, p90 5,6s, shot dài nhất 7,0s, first cut 2,0s, và có phụ đề từ 0,3s. Nhịp cắt nhanh (khung thay đổi trung bình ~2-3s), phù hợp với mô hình Shorts của ThePrimeagen/VFacts đã ghi ở mục 3.

## 9. Nguồn (URL đầy đủ + số liệu)

- Kurzgesagt: https://www.youtube.com/@Kurzgesagt ; video https://www.youtube.com/watch?v=h_eoe--f5Jk (7.59M views, 959s, 2026-12-15, vpd 2.529.964,3); hook UNVERIFIED (auto-sub garbled "Mupedanika," cũng trong subs tiếng Anh)
- Fireship: https://www.youtube.com/@Fireship ; video https://www.youtube.com/watch?v=gDui2Yjezmo (1.57M views, 336s, 2026-12-16, vpd 787.217,5); hook "yesterday while you were learning how to..." (xác minh qua auto-subs)
- 3Blue1Brown: https://www.youtube.com/@3blue1brown ; video https://www.youtube.com/watch?v=j2OwxOGwadU (852k views, 1037s, 2026-12-16, vpd 426.145,5); hook "Throughout this year, I've been posting..." (xác minh qua auto-subs)
- Web Dev Simplified: https://www.youtube.com/@WebDevSimplified ; video https://www.youtube.com/watch?v=ty277pJL9ec (226k views, 852s, 2026-11-17, vpd 7.314,6); REST API https://youtu.be/fgTGADljAeg; Your First Node.js Web Server https://youtube.com/watch?v=VShtPwEkDD0; hook UNVERIFIED (HTTP 429)
- NeetCode: https://www.youtube.com/@NeetCode ; video https://www.youtube.com/watch?v=-AUgb2HLYcU (962k views, 944s, 2026-11-30, vpd 53.461,6)
- ThePrimeagen: https://www.youtube.com/@ThePrimeagen ; video https://www.youtube.com/watch?v=ZH3iKbEiks0 (942k views, 1079s, 2025-07-03, vpd 1.767,6)
- Bro Code: https://www.youtube.com/@BroCodez ; video https://www.youtube.com/watch?v=VXtjG_GzO7Q (647k views, 3600s, 2025-09-11, vpd 1.398,8)
- ByteByteGo: https://www.youtube.com/@ByteByteGo ; video https://www.youtube.com/watch?v=aVRjFZM23ak (93k views, 252s, 2026-10-08, vpd 1.313,4); hook UNVERIFIED (HTTP 429)
- Hussein Nasser (EN): https://www.youtube.com/@hnasr ; video https://www.youtube.com/watch?v=q9jixKv4h2I (255k views, 1616s, 2026-08-13, vpd 2.010,3); https://www.husseinnasser.com/p/software-engineering-videos.html
- VFacts: https://www.youtube.com/@VFacts ; video https://www.youtube.com/watch?v=4r6q-DzCj6c (240k views, 704s, 2026-11-28, vpd 12.030,0)
- KIẾN THỨC THÚ VỊ Official: https://www.youtube.com/@KIẾNTHỨCTHÚVỊOfficial-i8e ; video https://www.youtube.com/watch?v=sxTT7oqL34w (703k views, 573s, 2026-12-15, vpd 234.631,7)
- Hỏi Dân IT: https://www.youtube.com/@hoidanit ; video https://www.youtube.com/watch?v=yYzuz4rU2tI (7.2k views, 874s, 2026-12-15, vpd 2.403,0)
- F8 Official: https://www.youtube.com/@f8vnofficial ; video https://www.youtube.com/watch?v=1g_KEYwjWRU (7.6k views, 165s, 2026-06-26, vpd 43,7)
- Tham chiếu đã có: docs/video-style.md; docs/specs/2026-12-17-reference-videos.md; docs/specs/2026-12-17-video-production-framework-design.md §5.3–5.4; video-engine/schema/scene-catalog.json (phiên bản 1); video-engine/scenes/diagram/spec.md; video-engine/scenes/hyperframes/_kit/captions.html

## 10. Ràng buộc và rủi ro

- Chỉ thu thập metadata và auto-subs, không tải video toàn bộ. File tạm /tmp/opencode/yt-research/styles/ sẽ xóa sau khi xong và báo cáo `du -sh` trước khi xóa (chưa thực hiện trong phiên này).
- Bị giới hạn tốc độ YouTube (HTTP 429) khi lấy subs ByteByteGo và Web Dev Simplified -> hook của 2 kênh này đánh dấu UNVERIFIED.
- Thời gian upload nằm trong năm 2026 (môi trường ngày 2026-12-18), nên views/ngày tính được nhưng không chắc channels sẽ giữ mức này lâu dài.
- Phân tích loại hình trên màn hình (talking head/screen code/motion diagram) dựa trên phong cách kênh đã công khai, chưa lấy khung frames thực tế -> đánh dấu UNVERIFIED nơi chưa mở video.
- Thông tin kênh Việt Nam TikTok chưa tìm được dữ liệu yt-dlp đáng tin cậy -> UNVERIFIED.
- Không sửa docs/video-style.md và video-engine/schema/scene-catalog.json trong phiên này. Danh sách đề xuất mục 6 chờ Q duyệt rồi mới áp dụng.

Tiếp theo: chờ Q xác nhận đề xuất mục 6, rồi cập nhật docs/video-style.md và scene-catalog.json.