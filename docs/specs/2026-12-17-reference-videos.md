# Khảo sát video giải thích kỹ thuật tham khảo

Nguồn: nghiên cứu web, không sửa file nào khác. Ngôn ngữ bài viết: tiếng Việt. Mã định danh (id), tên kênh, tên video, URL, số liệu: tiếng Anh.

## Mục tiêu

Học cách các video giải thích lập trình/công nghệ thành công được XÂY DỰNG (cấu trúc cảnh, tốc độ cắt, cách hiện code, âm thanh, văn bản trên màn hình, mascots) để thiết kế mẫu cảnh cố định (scene templates) cho bài học của code-ladder:

- YouTube 16:9, 5–15 phút.
- TikTok/Shorts 9:16, 1–5 phút (trên 1 phút, tối đa 5 phút, móc đầu 3 giây).

## Kênh / video đã nghiên cứu (8–12 mục)

| # | Kênh / video | Url | Loại | Điểm mấu chốt |
|---|---|---|---|---|
| 1 | Fireship — "X in 100 Seconds" (Python, Docker…) | https://www.youtube.com/@Fireship | Giải thích ngắn | Nói nhanh 191–237 wpm, cắt cứng 4.2 lần/phút (evergreen), 19.2 lần/phút (tin tức), shot trung bình 14.3s (evergreen) / 3.1s (tin tức), không cuồng đối thoại, chú thích lên bản ghi thực |
| 2 | 3Blue1Brown — manim scenes | https://github.com/3b1b/videos | Toán/hàm hoạt hình | Một khái niệm mỗi video, bản vẽ xây theo thứ tự giọng nói, không khung đứng yên >2s |
| 3 | Reducible — GJK, BFS, march squares | https://github.com/nipunramk/Reducible | Giải thích thuật toán | Manim, một giả niệm mỗi cảnh, nhịp chậm hơn Fireship |
| 4 | Kurzgesagt — quy trình sản xuất | https://kurzgesagt.org/what-we-do?visit=videos | Khoa học hoạt hình | Nghiên cứu → kịch bản (mười bản nháp) → minh họa → ghi âm trước → âm nhạc/SFX riêng mỗi video |
| 5 | NeetCode — giải thuật phỏng vấn | https://www.youtube.com/c/neetcode | Hướng dẫn phỏng vấn | Màn hình code, trượt dài, giải thích bằng giọng một người |
| 6 | Code Aesthetic — "Why You Shouldn't Nest Your Code" | https://youtube.com/@CodeAesthetic | Kiến thức code | Bản trình chiếu code, emphasizes khớp với giọng nói, cắt theo nhịp |
| 7 | ByteByteGo — thiết kế hệ thống | https://www.youtube.com/ByteByteGo | Sistem design | Sơ đồ khối, so sánh A-vs-B, ngôn ngữ hình ảnh đồng bộ với sách |
| 8 | Hussein Nasser — Backend Engineering | https://www.husseinnasser.com/p/software-engineering-videos.html | Backend | Không kịch bản chặt, vẽ sơ đồ và demo thực tế, suy nghĩ lên tiếng |
| 9 | F8 Official (Việt Nam) | https://www.youtube.com/@f8vnofficial | Học lập trình VN | Khóa học có đầu tư âm thanh/hình ảnh, giáo trình có cấu trúc |
| 10 | VFacts (Việt Nam) | https://www.youtube.com/channel/UCf6gW1swSLhhsSQaOGNcM5w | Thông tin/Khoa học VN | Các video có số thứ tự, đầu tư kỹ, móc câu |
| 11 | ThePrimeagen shorts | https://youtube.com/c/ThePrimeagen/shorts | Coding dọc | Kịch ngắn, terminal, hiệu ứng văn bản dọc, cắt nhanh |
| 12 | shorts-kit (howznguyen, VN) | https://github.com/howznguyen/shorts-kit | Mẫu video dọc | Remotion, caption kịp thời từ, safe zone, BGM/SFX, mô phỏng kênh VN 120k view |

## Các loại cảnh thường dùng (scene types)

Dựa trên teardown Fireship [1], scriptwriting reference video-db [2], và terminal style Daena Digital [3]:

1. **Hook (móc câu)** — 3–5 giây, một câu gây tò mò, con số sorpresa, nhận xét gay gắt. Không mở bằng "hôm nay chúng ta sẽ nói về…".
2. **Analogy / đối tượng thực (literal object)** — apertura cho khái niệm bằng một vật thực (ví dụ: thùng container cho "container") đặt trên nền đen, trước khi sơ đồ bắt đầu.
3. **Diagram / sơ đồ** — một sơ đồ giữ toàn bộ phần, thay đổi một mảnh mỗi mệnh đề (thêm hộp, hoán lớp, vẽ nét), không bao giờ hiển thị sẵn hoàn chỉnh.
4. **Code walkthrough** — trình chỉnh sửa code hoạt hình, gõ từng dòng, highlight khớp đúng từ giọng nói đang đọc, zoom vào vùng cần nhấn.
5. **Terminal** — cửa sổ terminal ở giữa màn hình, code khối góc trên trái, từ khóa phát sáng xám trên xám đen.
6. **X-vs-Y / so sánh** — màn hình chia, antes-sau, hoặc nhóm thang ti luôn ở trên cùng.
7. **Lỗi (mistake)** — hiển thị sai rồi sửa, dùng cross-out / con dấu / vòng tay vẽ tròn.
8. **Tóm tắt (summary / takeaway)** — 5–10 giây, "điều quan trọng thực sự là…", văn bản lớn trên nền đen.
9. **CTA (kêu gọi hành động)** — 3–5 giây, đăng ký, xem liên kết, mã giảm giá.

## Độ dài khung trung bình / tần suất cắt

- Fireship evergreen ("Python in 100 Seconds"): 4.2 cắt cứng/phút, shot trung bình 14.3s, sự thay đổi trong khung 72 sự kiện/phút (code cuộn, từ nhảy nhót) chứ không phải cắt [1].
- Fireship tin tức ("DeepSeek"): 19.2 cắt cứng/phút, shot trung bình 3.1s, 89.7 sự thay đổi/phút [1].
- Terminal style (Daena Digital, mô phỏng Fireship): cắt mỗi 1.5–2.5 giây trên 9:16, một hình mới mỗi mệnh đề, không giữ khung hơn 1.5 giây [3].
- Quy tắc chung video-db explainer: đoạn 2–10 giây, điểm đỏa 3–5 giây, tối đa 3 câu mỗi đoạn; nhịp nhanh–nhanh–thở (hai đoạn 2–4s, một đoạn 5–8s) [2].
- BGM: cắt trên nhịp (mỗi nhịp thứ hai hoặc thứ tư ở 80–110 BPM), chuyển cảnh motion ở chia cụm [4].

## Cách hiện code

- Gõ từng dòng với con trỏ blinking (shorts-kit typewriter; Fireship-style Remotion [5]), không gõ từng chữ vì nhịp quá nhanh.
- Highlight chính xác từ/đoạn giọng nói đang đọc, phần ngoài block tối 50% [3].
- Zoom chỉ khi vùng code thực sự cần nhấn; giữ đủ ngữ cảnh để biết điều khiển nằm ở đâu [6].
- Không thu nhỏ màn hình để vừa khung; vùng đang nói là toàn bộ khung [3].
- Code ở góc trên trái, terminal ở giữa, nền tối, chữ trắng mono, accent một màu cho dòng đang hoạt động [1][3].

## Chuyển cảnh (transitions)

- Hard cut mặc định cho explainer (Fireship), cross-fade 0.5s cho briefing [2].
- Whoosh 400–500ms khi chuyển cảnh/trang chiếu, bắt đầu 10–20ms trước hình [7].
- Glitch 3–4 khung giữa các phần, tối đa 2 lần/video [3].
- Whip wipe nhanh khi chuyển chủ đề, năng lượng cao [2].
- Không dùng zoom chậm giữa các khung; cắt luôn [3].

## SFX (âm hiệu) và mật độ

| Loại SFX | Dùng khi | Thời lượng | Mức |
|---|---|---|---|
| Whoosh / swish | chuyển cảnh, trượt slide | 400–500ms | -18 đến -12 dB |
| Pop / pluck | văn bản xuất hiện, gạch đầu dòng | <200ms | -15 đến -12 dB |
| Click / tap | tương tác UI, bấm nút | <100ms | -20 đến -15 dB |
| Impact / hit | con số quan trọng, khám phá chính | <300ms | -12 đến -6 dB |
| Riser / swell | dẫn đến khám phá quan trọng | 1–3s | -18 đến -12 dB |

- Whoosh bắt đầu 10–20ms trước hình thay đổi (não xử lý âm nhanh hơn hình), đỉnh âm khớp với thời điểm thay đổi lớn nhất [7].
- Mỗi lần vật/rất/cảnh mới có một âm ngắn (click, thud, tick, whoosh), trộn âm bem dưới giọng nói [3].
- Một họa âm cho toàn video, ghi nguồn trong phần giải“是吗 [3].

## BGM (nhạc nền)

- Luận dụng nhạc không lời khi có giọng dịch (lyrics tranh với giọng nói) [7].
- BPM: bình tĩnh 60–80, chuẩn 90–110, sôi động 110–130, năng lượng cao 120–140 [7].
- Nhạc nền khi nói: -18 đến -20 dB (18–20 dB dưới giọng nói); complex topic đậm lên 22 dB [7].
- Ziel final: -14 LUFS integrated, true peak dưới -1.5 dBTP (YouTube/TikTok) [7].

## Văn bản trên màn hình (on-screen text)

- Dữ liệu gọi (data callout): chỉ một con số/câu ngắn mỗi đoạn, phải có trong kịch bản và có nguồn [3].
- Chữ đồng bộ từng từ, 3–5 từ mỗi trang, chữ trắng không bar, từ đang nói màu accent, nằm vùng an toàn dưới màn hình, không cùng hàng với nhãn [3].
- Gạch chân / highlight chính xác những từ giọng nói đang đọc [3].
- Số trên màn hình không được nếu không trong kịch bản và có nguồn [3].
- Headline stack: 2–4 tiêu đề thực, mỗi card có tên nguồn, card mới nhất trên cùng [3].

## Mascot / người trình diễn

- Fireship: mặt người chỉ 1% khung, faceless [1].
- Kurzgesagt: nhân vật tròn, mắt to, thân nhỏ, biểu cảm dễ đọc, làm từ hình tròn và viên thuốc [8].
- NeetCode / Hussein Nasser: một người nói lên terminal/màn hình, không mascots [9][10].
- Code-ladder (L0–L4 dạy học): khuyên không mascots, dùng diagram + code + terminal; nếu cần người thì một giọng-dịch không mặt.

## Cách lấp đầy khung dọc 9:16

- Mỗi khung lấp đầy từ ranh giới đến ranh giới; không hình nhỏ lửng trên nền đen (brief mode) [3].
- Safe zone:Caption nằm vùng an toàn dưới, tránh bị che bởi thanh tương tác TikTok/Shorts [11].
- Một hình cho mỗi mệnh đề, cắt mỗi 1.5–2.5s [3].
- Ký hiệu lớn (kinetic word) fällt từ trên xuống hoặc landing từ trên hình, màu accent, 2–3 khung/từ [3].
- Hình 0 (frame 0) là đối tượng chủ đề đã đặt trên nền cùng tiêu đề, hoặc tiêu đề chữDisplay trên hình đầu ở 40% 규모 [3]. Khung đầu phải là poster, không được đen trống.

[1] Fireship channel teardown: https://raw.githubusercontent.com/byrdter/jarvis/main/.agents/skills/jarvis-video-production/knowledge/FIRESHIP-CHANNEL-TEARDOWN.md
[2] video-db scriptwriting reference: https://github.com/video-db/agentic-streams/blob/main/content-creator/reference/scriptwriting.md
[3] Daena Digital Terminal style: https://daenadigital.com/resources/skills/terminal
[4] Domer.io music video editing BGM transitions: https://domer.io/blog/music-video-editing-bgm-selection-and-smooth-transitions
[5] Fireship-style Remotion (BrightCoding): http://blog.brightcoding.dev/2026/02/21/remotion-fireship-create-viral-videos-with-react-code/
[6] Overseeros how to edit screen recordings: https://overseeros.com/blog/how-to-edit-screen-recordings-for-youtube
[7] OpenMontage sound design: https://raw.githubusercontent.com/OpenMontageInc/OpenMontage/main/skills/creative/sound-design.md
[8] ContentRoof how to make Kurzgesagt-style videos: https://contentroof.com/guides/how-to-make-kurzgesagt-style-videos
[9] NeetCode channel: https://www.youtube.com/c/neetcode
[10] Hussein Nasser videos: https://www.husseinnasser.com/p/software-engineering-videos.html
[11] shorts-kit README: https://raw.githubusercontent.com/howznguyen/shorts-kit/main/README.md

## Mẫu sản xuất trước (pre-production templates) đã công bố

### Storyboard (mẫu cảnh)

Hero Video storyboard miễn phí: PDF 6 khung 16:9 và 4 khung 9:16, US Letter; bản PPTX/Slides có thể sửa [12]. Mỗi khung gồm: số cảnh, kích thước khung và góc quay, chuyển động máy ảnh, hành vi, đối thoại/giọng dịch, âm thanh/nhạc, thời lượng ước. Cách làm: bắt đầu từ kịch bản → đánh điểm hình thay đổi → liệt kê cảnh (shot list) → chọn tỷ lệ khung → vẽ khung (vẽ Stick figures được) → mũi tên chuyển động → ghi chú thời lượng → đọc như truyện tranh, kiểm tra thời lượng tổng bằng độ dài video. Lời khuyên produsen: vẽ trong khung tỷ lệ sẽ xuất bản (không cắt 16:9 thành 9:16 sau), giữ nhân vật/đối tượng nhất quán, cảnhayos Screen direction, đánh dấu cảnh nhấn (hero shot).

Story2Board mẫu trực đứng: shot_size, angle, camera_movement, equipment, focal_length, lighting, duration_sec, emotional_tone, narrative_purpose, dialogue, sound_design, notes, characters, props, reference_urls [13].

### Shot list (danh sách cảnh)

Shot list là bảng cùng các cảnh như storyboard, thêm chi tiết kỹ thuật cần cho bộ phim: ống kính, chuyển động, thời gian chuẩn bị. Dùng cùng storyboard trong phim quảng cáo [12]. Các cột khuyên dùng cho code-ladder: scene_id, shot_id, 시각 type (hook/diagram/code/terminal/summary/CTA), thời lượng, script line, code_snippet, visual_sync_anchor, SFX cue, BGM段,aspect (16:9/9:16), trạng thái (draft/verified).

### Asset list (danh sách tài sản)

Mẫu asset sheet (âm thanh): sx_wpn_sword_swing | BANK | MIX BUS | PRIORITY | ASSET TYPE (sfx/music/vo) | CATEGORY | TYPE (diegetic/non-diegetic) | PLAY (oneshot/loop) | LEVEL | SOURCE [14]. Dành cho code-ladder: mỗi capture màn hình, mỗi đoạn code, mỗi SFX, mỗi bản ghi giọng dịch cần nguồn và giấy phép; tách audio/video sources riêng.

### Sound design cue sheet (bảng chỉ thị âm thanh)

Mẫu sound cue sheet: # | SOURCE | DESCRIPTION | GO CUE | END CUE | NOTES [15][16]. OpenMontage skill sound-design đưa ra bảng SFX categories: whoosh, pop, click, riser, impact với thời lượng và mức dB [17]. Công việc spotting (spotting sheets) đánh dấu "cue" hoặc "mark" cho âm thanh/nhạc [18]. Cách dùng cho code-ladder: mỗi cắt cứng có một SFX cue; mỗi data callout có một pop; mỗi chuyển phần có whoosh.

[12] Hero Video storyboard template: https://herovideo.ai/guides/storyboard-template
[13] Story2Board vertical storyboard template: https://cdn.story2board.com/templates/vertical-video-storyboard-template.pdf
[14] Asset Sheet TEMPLATE: https://docs.google.com/spreadsheets/d/1wQmhLyawdB6LQSetHL395Y927okE7723Vl2wVKPIpd8/edit?usp=sharing
[15] Sound Cue Sheet Template: https://docs.google.com/spreadsheets/d/1ylKOdaxlrm3Aie1KgNeALBBQOIo3UqkOP_JvKmDYXQg/edit
[16] Sound Cue Sheet PDF: https://www.oakparktheatre.org/uploads/4/8/9/4/4894318/sound_cue_sheet.pdf
[17] OpenMontage sound design: https://raw.githubusercontent.com/OpenMontageInc/OpenMontage/main/skills/creative/sound-design.md
[18] Spotting for Sound Design: https://soundclass.weebly.com/6-spotting-for-sound-design.html

## Quy tắc cụ thể có thể đặt vào mẫu cảnh (scene template)

Mỗi quy tắc đi kèm số liệu (nếu nguồn đưa ra) và URL nguồn. "(chưa xác minh)" = chưa xem trực tiếp nguồn gốc, chỉ dựa trích dẫn thứ hai.

### Kịch bản và cấu trúc

- Móc đầu (hook): 3–5 giây, một câu gây tò mò / con số sorpresa / nhận xét gay gắt. Không mở bằng "hôm nay chúng ta sẽ nói về…". [2] (chưa xác minh)
- Một khái niệm / một ý chính mỗi đoạn. [1] (chưa xác minh)
- Tối đa 3 câu mỗi đoạn explainer; dài hơn thì tách thành hai đoạn. [2] (chưa xác minh)
- Nhịp explainer: nhanh–nhanh–thở (hai đoạn 2–4 giây, một đoạn 5–8 giây). [2] (chưa xác minh)
- Tóm tắt / takeaway: 5–10 giây, "điều quan trọng thực sự là…". [2] (chưa xác minh)
- CTA: 3–5 giây. [2] (chưa xác minh)
- Hài hước mỗi 60–90 giây (meme insert hoặc câu đùa phụ). [2] (chưa xác minh)
- Không dùng 3 đoạn liên tiếp cùng loại hình ảnh (trừ code explainer khác nội dung). [2] (chưa xác minh)
- Thiết bị Kurzgesagt: nghiên cứu → kịch bản (mười bản nháp) → minh họa → ghi giọng trước → animate theo giọng. [8] (chưa xác minh)

### Tốc độ và cắt

- Fireship evergreen: 4.2 cắt cứng/phút, shot trung bình 14.3s. [1]
- Fireship tin tức: 19.2 cắt cứng/phút, shot trung bình 3.1s. [1]
- Terminal / brief mode: cắt mỗi 1.5–2.5 giây trên 9:16, không giữ khung hơn 1.5 giây. [3] (chưa xác minh)
- Explainer explainer đoạn: 2–10 giây, điểm đỏa 3–5 giây. [2] (chưa xác minh)
- Cắt trên từ của transcript (word timings), không cắt theo nhịp nhạc. [3] (chưa xác minh)
- Nói nhanh: Fireship 191–237 wpm. [1]

### Hiện code

- Một đoạn code hiển thị khớp đúng từ giọng nói đang đọc (visual_sync_anchor). [2] (chưa xác minh)
- Gõ từng dòng với con trỏ, không gõ từng chữ. [3] (chưa xác minh)
- Zoom chỉ khi vùng code thực sự cần nhấn, giữ đủ ngữ cảnh điều khiển. [6] (chưa xác minh)
- Code ở góc trên trái, terminal ở giữa, nền tối, chữ trắng mono, accent một màu. [1][3] (chưa xác minh)

### Văn bản màn hình

- Một data callout (con số / câu ngắn) mỗi đoạn, phải trong kịch bản và có nguồn. [3] (chưa xác minh)
- Caption kịp thời từng từ, 3–5 từ mỗi trang, chữ trắng không bar, từ đang nói màu accent, vùng an toàn dưới, không cùng hàng nhãn. [3] (chưa xác minh)
- Số trên màn hình không được nếu không trong kịch bản và có nguồn. [3] (chưa xác minh)

### Âm thanh

- Whoosh bắt đầu 10–20ms trước hình thay đổi, thời lượng 400–500ms. [7] (chưa xác minh)
- Nhạc nền khi nói: -18 đến -20 dB (18–20 dB dưới giọng nói). [7] (chưa xác minh)
- Final mix: -14 LUFS integrated, true peak dưới -1.5 dBTP (YouTube/TikTok). [7] (chưa xác minh)
- Mỗi vật/rất/cảnh mới có một âm ngắn (click/thud/tick/whoosh). [3] (chưa xác minh)
- Một họa âm cho toàn video, ghi nguồn. [3] (chưa xác minh)

### Khung dọc 9:16

- Mỗi khung lấp đầy ranh giới đến ranh giới; không hình nhỏ lửng trên nền đen (brief mode). [3] (chưa xác minh)
- Caption vùng an toàn dưới, tránh bị che thanh tương tác. [11] (chưa xác minh)
- Frame 0 là đối tượng chủ đề trên nền + tiêu đề, hoặc tiêu đề chữDisplay trên hình đầu 40% 규모; không được đen trống. [3] (chưa xác minh)

### Mascot / người trình diễn

- Không mascots (code-ladder faceless), dùng diagram + code + terminal; giọng-dịch không mặt nếu cần người. (quy tắc nội bộ, chưa có nguồn) (chưa xác minh)

### Sản xuất trước

- Storyboard: một khung cho mỗi cảnh, số cảnh + kích thước + góc + chuyển động máy ảnh + hành vi + giọng dịch + âm thanh + thời lượng. [12] (chưa xác minh)
- Shot list: scene_id, shot_id, loại cảnh, thời lượng, dòng script, code_snippet, 시각_sync_anchor, SFX cue, BGM段, tỷ lệ khung, trạng thái. (quy tắc nội bộ) (chưa xác minh)
- Asset list: mỗi capture, đoạn code, SFX, bản ghi giọng dịch cần nguồn và giấy phép; tách audio/video. (quy tắc nội bộ) (chưa xác minh)
- Sound cue sheet: # | SOURCE | DESCRIPTION | GO CUE | END CUE | NOTES. [15][16] (chưa xác minh)

## Tài liệu tham khảo (URL đầy đủ)

[1] Fireship channel teardown (2026-08-22): https://raw.githubusercontent.com/byrdter/jarvis/main/.agents/skills/jarvis-video-production/knowledge/FIRESHIP-CHANNEL-TEARDOWN.md
[2] video-db scriptwriting reference: https://github.com/video-db/agentic-streams/blob/main/content-creator/reference/scriptwriting.md
[3] Daena Digital Terminal style: https://daenadigital.com/resources/skills/terminal
[4] Domer.io music video editing BGM transitions: https://domer.io/blog/music-video-editing-bgm-selection-and-smooth-transitions
[5] Fireship-style Remotion (BrightCoding): http://blog.brightcoding.dev/2026/02/21/remotion-fireship-create-viral-videos-with-react-code/
[6] Overseeros how to edit screen recordings: https://overseeros.com/blog/how-to-edit-screen-recordings-for-youtube
[7] OpenMontage sound design: https://raw.githubusercontent.com/OpenMontageInc/OpenMontage/main/skills/creative/sound-design.md
[8] ContentRoof how to make Kurzgesagt-style videos: https://contentroof.com/guides/how-to-make-kurzgesagt-style-videos
[9] NeetCode channel: https://www.youtube.com/c/neetcode
[10] Hussein Nasser videos: https://www.husseinnasser.com/p/software-engineering-videos.html
[11] shorts-kit README: https://raw.githubusercontent.com/howznguyen/shorts-kit/main/README.md
[12] Hero Video storyboard template: https://herovideo.ai/guides/storyboard-template
[13] Story2Board vertical storyboard template: https://cdn.story2board.com/templates/vertical-video-storyboard-template.pdf
[14] Asset Sheet TEMPLATE: https://docs.google.com/spreadsheets/d/1wQmhLyawdB6LQSetHL395Y927okE7723Vl2wVKPIpd8/edit?usp=sharing
[15] Sound Cue Sheet Template: https://docs.google.com/spreadsheets/d/1ylKOdaxlrm3Aie1KgNeALBBQOIo3UqkOP_JvKmDYXQg/edit
[16] Sound Cue Sheet PDF: https://www.oakparktheatre.org/uploads/4/8/9/4/4894318/sound_cue_sheet.pdf
[17] OpenMontage sound design: https://raw.githubusercontent.com/OpenMontageInc/OpenMontage/main/skills/creative/sound-design.md
[18] Spotting for Sound Design: https://soundclass.weebly.com/6-spotting-for-sound-design.html

<!-- END -->


