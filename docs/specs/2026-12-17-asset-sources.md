# Nguồn tài sản và cách tổ chức thư viện video bài học lập trình

- Ngày: 2026-12-17
- Người thực hiện: worker OpenCode (t1), theo yêu cầu lead t1c
- Phạm vi: nghiên cứu web chỉ, viết MỘT file `docs/specs/2026-12-17-asset-sources.md`; không sửa file khác, không commit
- Mục tiêu: danh sách nơi lấy và cách xếp thư viện tài sản cộng dồn cho video dạy lập trình (YouTube 16:9 5–15 phút + TikTok 9:16 1–5 phút, tài hợp quyên, render ngoại tuyến trên CPU bằng HyperFrames)
- Ngôn ngữ: văn tiếng Việt; mã, id, tên thư mục, tên file, thẻ bằng tiếng Anh
- Mọi luận điểm có dẫn URL; điều chưa xác minh ghi `(chưa xác minh)`

## 1. Nguồn tài sản theo loại

Mỗi hàng là một nguồn đã đọc trang bản quyền/trung tâm trợ giúp. Thành viên của bảng:

- `Nguồn`: tên và id dùng trong thư viện
- `URL`: trang chính hoặc trang bản quyền
- `Giấy phép`: tên chính xác, liên kết bản quyền
- `Ghi nguồn?`: bắt buộc hay không
- `Video thu tiền YouTube/TikTok?`: được hay không
- `Tải ngoại tuyến?`: có tải file về máy hay không
- `API key?`: cần khóa hay không
- `Ghi chú`: nhãn hiệu, hạn chế, điều không chắc

### 1.1 Âm hiệu ứng (SFX)

Dùng cho: whoosh, pop, click, gõ phím, ding/thành công, buzzer/lỗi, riser, swoosh. Ưu tiên CC0 hoặc giấy phép thương mại không ghi nguồn, để video monetized không phải nhớ dẫn nguồn hàng trăm file.

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| Kenney (sfx-kenney) | https://kenney.nl/assets/category:Audio ; ví dụ https://kenney.nl/assets/interface-sounds (click, button), https://kenney.nl/assets/digital-audio, https://kenney.nl/assets/sci-fi-sounds, https://kenney.nl/assets/impact-sounds, https://kenney.nl/assets/music-jingles | Creative Commons CC0 1.0 Universal (https://creativecommons.org/publicdomain/zero/1.0/) | Không yêu cầu | Có (dùng được trong dự án thương mại không giới hạn) | Có, ZIP mỗi gói; gói All-in-1 60.000+ tài sản (https://kenney.itch.io/kenney-game-assets) | Không | Tất cả gói âm trên kenney.nl trong search đều ghi CC0. Gói All-in-1 trả phí $19.99 (xem trên itch.io) nhưng từng gói âm miễn phí. Có số lượng gói âm giới hạn; whoosh/swoosh/riser có thể thiếu, bổ sung từ Freesound CC0 |
| Freesound (sfx-freesound) | https://freesound.org/ ; luật: https://freesound.org/help/faq/ | CC0 / CC BY / CC BY-NC tùy từng âm (chọn lọc theo giấy phép trước khi tải) | CC0: không; CC BY: bắt buộc | CC0 và CC BY được; CC BY-NC không được (kênh monetized) | Có, nhưng bắt buộc đăng nhập/tài khoản để tải file gốc (xem trên trang âm và FAQ) | Không (dùng web) | Nên lọc `license: CC0` rồi mở từng trang âm để xác nhận giấy phép bản quyền ngay bên nút tải; keep creator + URL cho nhật ký cho dù CC0 không bắt buộc dẫn nguồn (https://freesound.org/help/faq/) |
| Pixabay âm thanh (sfx-pixabay) | https://pixabay.com/ ; bản quyền: https://pixabay.com/service/license-summary/ ; điều khoản: https://pixabay.com/service/terms | Pixabay Content License | Không bắt buộc (ghi nguồn được khuyến khích) | Có, trong tác phẩm sáng tạo lớn hơn, không bán/chia file riêng lẻ | Có, nút Free Download trên trang từng nội dung | Không | Cấm bán/chia lại nội dung dưới dạng đứngalone (không công sức sáng tạo); nội dung chứa nhãn hiệu/picture người nhận diện có thể vẫn bị quyền bên thứ ba (https://pixabay.com/service/terms) |
| Mixkit (sfx-mixkit) | https://mixkit.co/free-sound-effects/ (liệt kê trong bảng so sánh: https://freebiefy.com/free/sound-effects) | Mixkit Sound Effects Free License | Không yêu cầu | Có | Có, không cần đăng ký | Không | Giới hạn: không bán/chia lại các file âm thanh riêng lẻ (xem bảng freebiefy) |
| OpenGameArt (sfx-opengameart) | https://opengameart.org/ | Tùy từng tài sản (CC0, CC BY, v.v.; đọcLicense trên trang từng file) | Tùy từng file | Tùy từng file | Có | Không | Cần lọc và xem từng file, cùng cách làm Freesound |

Lưu ý gói âm khuyên dùng đầu tiên: Kenney CC0 (gắn kết nhất, không ghi nguồn) + Freesound CC0 cho những âm Kenney không có (whoosh, riser, swoosh, gõ phím, buzzer lỗi).

### 1.2 Nhạc nền (BGM)

Dùng cho nền lo-fi/ambient dưới giọng đọc, không Có lời (lời sẽ chệch giọng). Nhạc nền phải về nguyên giảm âm khi giọng nói (xem mục 2).

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| YouTube Audio Library (bgm-ytal) | https://support.google.com/youtube/answer/3376882 ; vào qua YouTube Studio hoặc https://youtube.com/audiolibrary | YouTube Audio License (một số mang Creative Commons) | Chỉ bắt buộc đối với faixa mang giấy phép Creative Commons (dẫn trong mô tả video) | Có, nếu trong YouTube Partner Program; YouTube khẳng định nội dung sẽ không bị Content ID yêu cầu quyền (https://support.google.com/youtube/answer/3376882) | Có, tải MP3 | Không | Chỉ YouTube cam kết an toàn bản quyền; dùng bên ngoài YouTube YouTube không hướng dẫn (chưa xác minh đối với TikTok); faixas Creative Commons cần dẫn nguồn, faixas chuẩn không cần; nhạc mới thêm hai tháng một lần |
| Pixabay âm nhạc (bgm-pixabay) | https://pixabay.com/music/ ; bản quyền: https://pixabay.com/service/license-summary/ | Pixabay Content License | Không bắt buộc | Có | Có | Không | Một số faixa được đăng ký Content ID bởi tác giả, có thể nhận claim ngay khi dùng đúng phép; Pixabay cấp giấy phép để kháng cho faixa đó, giữ liên kết tải + tên file + bản quyền làm bằng chứng (https://mubert.com/blog/pixabay-music-licence-content-id-claims) |
| Incompetech (bgm-incompetech) | https://incompetech.com/music/royalty-free/faq.html | Creative Commons CC BY 4.0 (phía miễn phí) | Bắt buộc: dẫn tác giả trong mô tả | Có, nếu dẫn nguồn; không dẫn thì mua giấy phép trả phí | Có | Không | Kevin MacLeod; không dẫn nguồn = cần giấy phép trả phí (xem bảng trong https://mubert.com/blog/free-music) |
| Free Music Archive (bgm-fma) | https://freemusicarchive.org/ ; hướng dẫn giấy phép: https://freemusicarchive.org/License_Guide | Tùy từng faixa (CC0, CC BY, CC BY-SA, NC, …) | Tùy từng faixa | Chỉ faixa CC0 / CC BY / BY-SA (không NC) | Có | Không | Phải xem giấy phép từng faixa trước khi dùng trong video monetized |
| Mixkit nhạc (bgm-mixkit) | https://mixkit.co/free-music/ (liệt kê trong bảng: https://sonilo.com/blog/comparisons/best-royalty-free-music-sites-2026) | Mixkit license | Không yêu cầu | Có (online và quảng cáo; không TV/radio/game/CD/DVD) | Có | Không | Không dùng làm nhạc chính của sản phẩm/template |

Ưu tiên đầu tiên: YouTube Audio Library faixa chuẩn (không ghi nguồn, an toàn Content ID trên YouTube) và Pixabay nhạc (không ghi nguồn, nhớ bằng chứng tải để kháng Content ID).

### 1.3 Icon công nghệ (Java, Python, Node, React, PostgreSQL, Kafka, …)

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| Simple Icons (icon-tech-simple) | https://simpleicons.org/ ; mã: https://github.com/simple-icons/simple-icons ; tuyên bố: https://github.com/simple-icons/simple-icons/blob/master/DISCLAIMER.md | CC0-1.0 cho vecto (có ngoại lệ per-icon) | Không bắt buộc (ghi nguồn được trân trọng) | Có (dùng để chỉ/reference công nghệ, không gợi ý sự tán thành) | Có, tải SVG từng icon hoặc toàn bộ npm/GitHub | Không | 36 icon có điều phi thương mại/phi biến đổi/tùy chỉnh; Java bị loại bản 7.0.0 do thư từ luật sư Oracle (https://github.com/simple-icons/simple-icons/issues/7378); vecto là CC0 nhưng nhãn hiệu vẫn thuộc chủ sở hữu — đọc hướng dẫn của từng thương hiệu trước khi dùng logos |
| Devicon (icon-tech-devicon) | https://devicon.dev/ ; mã: https://github.com/devicon/devicon | MIT | Giữ thông báo bản quyền + bản quyền khi sao chép file | Có (MIT cho phép thương mại) | Có, SVG hoặc font | Không | 657 công nghệ (có Java, PostgreSQL, Kafka, v.v.), mỗi công nghệ có biến thể `original`/`plain`/`line` và `*-wordmark` (https://iconoop.com/devicon-icons.html); nhãn hiệu vẫn thuộc chủ sở hữu, MIT không cấp quyền nhãn hiệu |
| Trademark (luật nhãn hiệu) | — | — | — | — | — | — | CC0/MIT chỉ cấp quyền bản quyền vecto, không cấp quyền nhãn hiệu. Dùng logo để *trỏ* đến công nghệ ("làm với React", "cơ sở dữ liệu PostgreSQL") là rủi ro thấp; dùng như biểu tượng chứng nhận, đối tác hoặc gợi ý được chủ nhãn hiệu tán thành là rủi ro cao. Mỗi thương hiệu có hướng dẫn riêng (ví dụ Node.js: https://nodejs.org/en/about/branding; Python PSF: https://python.org/psf/trademarks/) |

Khuyên dùng: Devicon cho công nghệ lập trình (có Java, mà Simple Icons đã loại), Simple Icons cho nhãn hiệu tiêu dùng còn thiếu; mỗi logo ghi `source` và `brand_guidelines` trong metadata.

### 1.4 Icon giao diện (UI)

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| Tabler Icons (icon-ui-tabler) | https://tabler.io/icons ; mã: https://github.com/tabler/tabler-icons | MIT | Giữ thông báo khi sao chép file; không bắt buộc hiển thị trong giao diện | Có | Có, SVG/PNG/PDF/EPS, npm | Không | 6.898 icon, lưới 24×24, nét 2px, có bản outline và filled |
| Lucide (icon-ui-lucide) | https://lucide.dev/ ; mã: https://github.com/lucide-icons/lucide | ISC (các icon từ Feather là MIT) | Giữ thông báo khi sao chép file | Có | Có, SVG, npm | Không | Không chấp nhận logo thương hiệu; thích hợp icon thao tác (menu, chercher, cài đặt, code) |
| Phosphor Icons (icon-ui-phosphor) | https://phosphoricons.com/ ; mã: https://github.com/phosphor-icons/core | MIT | Giữ thông báo khi sao chép file | Có | Có, SVG theo trọng nét | Không | 6 trọng nét; bộ icon không có bản mới kể từ 2024 (chưa xác minh ngày chính xác mới nhất) |

Khuyên dùng: Tabler Icons làm bộ UI mặc định (nhiều biểu tượng nhất, MIT, không gói trả phí), Lucide làm phụ cho icon thao tác tinh tế.

### 1.5 Minh họa / nền / texture

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| unDraw (illustration-undraw) | https://undraw.co/illustrations ; bản quyền: https://undraw.co/license | unDraw License (tùy chỉnh, không phải MIT/CC0) | Không bắt buộc | Có | Có, SVG/PNG, chọn màu trước khi tải | Không | Cấm biên tập lại thành dịch vụ cạnh tranh, cấm chia lại dạng gói/pack, cấm dùng đào tạo AI; một số minh họa chứa logo thương hiệu chỉ dùng để đại diện thương hiệu đó (https://undraw.co/license) |
| Open Doodles (illustration-opendoodles) | https://opendoodles.com/ ; bản quyền: http://creativecommons.org/publicdomain/zero/1.0/ | CC0 Public Domain | Không cần | Có | Có, SVG/PNG/GIF | Không | Bộ nhỏ (33 doodle trên trang chủ, unverified count mới nhất), vẽ phác thảo, phù hợp trang 404, blog, empty state |
| Humaaans (illustration-humaans) | https://humaaans.com/ | CC0 Public Domain | Không cần | Có | Có, SVG/PNG | Không | Người bằng các bộ phận thay đổi, phù hợp trang SaaS, empty/error/success state |
| Open Peeps (illustration-openpeeps) | https://openpeeps.com/ | CC0 | Không cần | Có | Có, SVG/PNG | Không | Phác thảo người theo tổ hợp, 584.688 tổ hợp nêu trên trang (chưa xác minh con số hiện tại) |
| Openclipart (illustration-openclipart) | https://openclipart.org/ ; FAQ: https://openclipart.org/faq | CC0 1.0 | Không cần | Có, kể cả thương mại không giới hạn | Có, SVG | Không | 187.066 clipart (con số trên trang, chưa xác minh độc lập), chất lượng không đồng nhất, phù hợp nội dung giáo dục/in hoạt |

Khuyên dùng: unDraw cho cảnh lập trình/code (màu chủ đạo thể brand, không ghi nguồn) nhưng không chia lại gói; Open Doodles/Humaaans/Open Peeps (CC0) làm phù hợp nếu cần tái phân phối hoặc không muốn ràng buộc thêm.

### 1.6 Ảnh, nền, texture

| Nguồn (id) | URL | Giấy phép | Ghi nguồn? | Video thu tiền? | Tải ngoại tuyến? | API key? | Ghi chú |
|---|---|---|---|---|---|---|---|
| Unsplash (photo-unsplash) | https://unsplash.com/ ; bản quyền: https://unsplash.com/license | Unsplash License | Không bắt buộc (ghi nguồn được trân trọng) | Có | Có | Không | Cấm bán ảnh không chỉnh sửa đáng kể; cấm sưu tầm ảnh Unsplash để làm dịch vụ cạnh tranh; ảnh có khuôn mặt/nhãn hiệu có thể vẫn bị quyền bên thứ ba (https://help.unsplash.com/en/articles/2612315-can-i-use-unsplash-photos-for-personal-or-commercial-projects) |
| Pexels (photo-pexels) | https://www.pexels.com/ ; bản quyền: https://www.pexels.com/license/ ; điều khoản: https://www.pexels.com/terms-of-service | Pexels License (một số nội dung CC0) | Không bắt buộc | Có | Có | Không | Cấm bán/chia lại nội dung nguyên bản; cấm gợi ý tác giả hoặc nhãn hiệu trong ảnh tán thành sản phẩm của bạn; Pexels có video miễn phí hữu ích cho B-roll |
| Pixabay ảnh (photo-pixabay) | https://pixabay.com/ ; bản quyền: https://pixabay.com/service/license-summary/ | Pixabay Content License | Không bắt buộc | Có | Có | Không | Cùng quy tắc nội dung độc lập với phần âm thanh ở trên |
| Wikimedia Commons (photo-commons) | https://commons.wikimedia.org/wiki/Commons:Simple_media_reuse_guide | Tùy từng file (CC BY, CC BY-SA, công cộng, …) | Tùy từng file (thường bắt buộc) | Tùy từng file | Có | Không | Mỗi trang file ghi giấy phép riêng; kiểm tra trước khi dùng thương mại (xem hướng dẫn trên trang) |

Khuyên dùng: Unsplash/Pexels cho ảnh làm việc, văn phòng, máy tính (nền video); Wikimedia Commons cho ảnh đối tượng/sự kiện thực với kiểm tra giấy phép từng file.

## 2. Quy tắc âm thanh cho video giải thích

Áp dụng cho cả YouTube dài hình và TikTok dọc. Nguyên tắc: giọng là anchor; không có âm nhạc, SFX hoặc nền che vào từ nào.

### 2.1 Mục tiêu âm lượng xuất bản (LUFS)

| Tiêu chuẩn | Mục tiêu | Nút cao thực (true peak) | Ghi chú |
|---|---|---|---|
| YouTube | ≈ −14 LUFS tích lũy | ≤ −1 dBTP | YouTube không công bố con số chính thức; các đoán độc lập nhất quán tại −14, YouTube chỉ giảm âm video quá to, không tăng video yên tĩnh (https://voicefinder.io/en/blog/what-is-lufs; https://www.sounddesignrv.com/en/insights/what-lufs-to-deliver-a-video-instagram-youtube-tv-cinema; kiểm tra qua “Stats for nerds” của trình phát) |
| TikTok / Instagram / Reels | ≈ −14 LUFS (ước lượng) | ≤ −1 dBTP | Không có con số công bố; một master dùng chung cho cả ba nền tảng (https://cutscore.io/blog/lufs-for-tiktok; https://www.storycut.com/blog/best-lufs-for-tiktok-youtube-shorts; các con số cho TikTok chưa chính thức — chưa xác minh) |

Kiểm tra tích lũy trước khi xuất bằng FFmpeg `ebur128`/`loudnorm` (ví dụ: `ffmpeg -i input.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -` — lệnh mẫu từ https://vibephil.com/en/articles/youtube-audio-levels).

### 2.2 Giọng đọc (voiceover)

- Giọng ổn định, rõ trên loa điện thoại; đỉnh xung khoảng −6 đến −3 dBFS là điểm khởi đầu (https://stocksounds.io/guides/how-to-mix-music-under-voiceover/).
- Nhạc nền phải dưới giọng khi có người nói. Các nguồn đề xuất:
  - 10–20 dB dưới đỉnh giọng; hướng gần 20 dB cho hướng dẫn và phỏng vấn (https://otomusu.com/en/columns/bgm-volume-balance/; https://everysong.app/blog/how-loud-should-background-music-be).
  - 15–20 dB dưới giọng là quy tắc khởi đầu phổ biến (https://stocksounds.io/guides/how-to-mix-music-under-voiceover/; https://kudoflix.com/blog/2026/11/22/music-volume-in-videos).
  - AES khuyên ít nhất 10 LU giữa bình luận và nhạc, 15 LU giữa bình luận và nền (https://aes.org/publications/elibrary-page/20308.pdf).
  - WCAG 2.2 tiêu chí 1.4.7 yêu cầu âm nền trong nội dung âm thanh ghi trước ít nhất 20 dB dưới giọng nói trước mặt, trừ âm d occasional 1–2 giây (nêu trong https://cutlia.com/en/guides/background-music-volume; URL chính thức của tiêu chí WCAG chưa mở lại — chưa xác minh).
- Không dùng nhạc có lời dưới giọng nói (lời đụng vào lời nói).

### 2.3 Giảm âm nền tự động (ducking)

- Giảm nhạc chỉ khi giọng nói có mặt, rồi dâng lại trong khoảng lặng; tạo đường dịt 0,3–1 giây để không bị “hút thở” (https://otomusu.com/en/columns/bgm-volume-balance/; https://mixider.com/blog/mix-music-under-voiceover-audio-ducking).
- Lượng giảm khi nói: 6–12 dB là điển hình (Audacity Auto Duck mặc định 12 dB; https://img.ly/glossary/audio-ducking); więcej hơn thì có thể thấy nhạc bập bõng với mỗi câu.
- Thiết lập: attaque nhanh 10–50 ms, release chậm 300 ms–1 giây (https://mixider.com/blog/mix-music-under-voiceover-audio-ducking).
- Cuối cùng lắng nghe trên loa điện thoại và tai nghe, không chỉ tai nghe studio.

### 2.4 Mật độ SFX

- Sقف cứng: một âm hiệu ứng mỗi 4–5 giây, tối đa; không bao giờ hai âm ở hai lần cắt liền nhau. Video 60 giây: tối đa khoảng 12, thường nghe tốt nhất 3–6 (https://zellahq.com/blog/how-many-sound-effects-is-too-many-in-a-video).
- Video giáo dục dài hình: khoảng 2–3 âm cố định mỗi phút là tiêu chuẩn nội dung mọt normes; video 10 phút thường có 20–40 âm deliberate (https://youtubesfx.com/guides/how-to-add-sound-effects-to-youtube-videos).
- Giải thích motions graphics: 4–12 âm mỗi phút, chỉ âm các sự kiện quan trọng (https://raw.githubusercontent.com/cig13zs/hf-kit/main/research/knowledge/sound-design.md — phần suy luận thực hành, chưa có nguồn chính thức gắn kèm).
- Kiểm tra: phát lại nửa âm lượng; nếu vẫn nhận ra từng âm thanh rõ rệt, thì nhiều quá hoặc quá to. Mỗi âm phải đánh dấu một sự kiện; nếu không đánh dấu gì, xóa đi (https://www.videotto.com/blog/add-sound-effects-and-meme-edits).
- SFX không bao giờ to hơn giọng nói (https://pireel.com/en/blog/sound-effects-for-talking-head-videos).

### 2.5 Nối loại SFX với loại chuyển cảnh

| Sự kiện hình ảnh | SFX khuyên dùng | Vị trí thời điểm | Mức típ | Ghi chú |
|---|---|---|---|---|
| Chuyển phần/chủ đề mới (whoosh) | whoosh / swoosh | Bắt đầu 2–4 khung hình trước lần cắt, điểm to lớn nhất chính xác trên khung hình cắt | −12 dB đến −16 dB là phổ biến cho impact; whoosh mềm hơn | https://youtubesfx.com/guides/how-to-add-sound-effects-to-youtube-videos; https://raw.githubusercontent.com/cig13zs/hf-kit/main/research/knowledge/sound-design.md (lead 4–10 khung hình, sync trên sự kiện) |
| Khai báo quan trọng / thống kê / so sánh trước-sau | impact hit | Chính xác trên khung hình phát hiện | −12 đến −16 dB, để được cảm nhận | https://youtubesfx.com/guides/sound-effects-for-every-type-of-youtube-video |
| Xử tràng trước khi khám phá | riser | Bắt đầu 2–3 giây trước khi khám phá, kết thúc đúng lúc impact | Dần cao hơn | https://youtubesfx.com/guides/sound-effects-for-every-type-of-youtube-video |
| Văn bản/hình ảnh xuất hiện | pop | Lúc phần tử xuất hiện | Nhẹ, dưới giọng | https://pireel.com/en/blog/sound-effects-for-talking-head-videos |
| Bấm nút giao diện trên màn hình | click | Lúc nhả chuột/bấm trên màn hình | Nhẹ | Từ gói Kenney interface-sounds (click/button CC0) |
| Thao tác thành công | ding / success | Lúc hiệnTick chọn hoặc kết quả đúng | Nhẹ, tông cao | Không che từ |
| Sai lầm / kết quả sai | buzzer / error buzz | Lúc hiện bản sai hoặc kết quả sai | Nhẹ, tông thấp | Đánh dấu sai, không làm gián đoạn lời đọc |
| Gõ mã trên màn hình | keyboard typing | Lúc con trỏ di chuyển trên code | Nhất là nền, rất nhẹ | Tránh nếu voce đọc đang diễn giải từng dòng code |

## 3. Cách studio tổ chức thư viện tài sản

### 3.1 Quy ước tên file (id không khoảng cách)

Mẫu: `<domain>__<subtype>__<descriptor>__v<version>.<ext>`

Ví dụ thực tế cho code-ladder:

- `sfx__ui__click__v1.wav` — nút bấm giao diện (Kenney CC0)
- `sfx__ui__pop__v1.wav` — văn bản xuất hiện
- `sfx__system__keyboard-typing__v1.wav` — gõ phím nền
- `sfx__ui__ding-success__v1.wav` — thành công
- `sfx__ui__error-buzz__v1.wav` — sai lầm
- `sfx__transition__whoosh__v1.wav` — chuyển phần
- `sfx__transition__swoosh__v1.wav` — chuyển cảnh nhẹ
- `sfx__transition__riser__v1.wav` — xử tràng
- `bgm__lofi__under-voice__v1.mp3` — nền dưới giọng (YouTube Audio Library hoặc Pixabay)
- `icon__tech__java__v1.svg` — Devicon (Simple Icons đã loại Java, xem DISCLAIMER.md)
- `icon__tech__python__v1.svg`, `icon__tech__nodejs__v1.svg`, `icon__tech__react__v1.svg`, `icon__tech__postgresql__v1.svg`, `icon__tech__kafka__v1.svg`
- `icon__ui__menu__v1.svg`, `icon__ui__code__v1.svg` — Tabler/Lucide
- `illustration__undraw__coding__v1.svg` — unDraw
- `photo__unsplash__workspace__v1.jpg` — nền văn phòng/làm việc

Quy tắc đặt tên:
- Không khoảng cách, không ký tự đặc biệt ngoài `__` và `-`; dùng chữ thường.
- `id` = tên file bỏ phần mở rộng, dùng làm khóa trong metadata.
- Khi thay thế file, giữ id, tăng `v`, diabol file cũ vào `archive/` thay vì xóa (để video cũ không bị hỏng liên kết).

### 3.2 Bố cục thư mục đề xuất

```
video-engine/library/
├── index.json                # đăng ký toàn bộ tài sản (mỗi mục là một bản metadata)
├── credits.md                # nhật ký dẫn nguồn (attribution log), theo từng bài học
├── CHANGELOG.md              # phiên bản của chính thư viện này
├── archive/                  # phiên bản cũ của file đã thay thế
├── sfx/                      # sfx__*.wav
├── bgm/                      # bgm__*.mp3
├── icons/
│   ├── tech/                 # icon__tech__*.svg (Devicon, Simple Icons)
│   └── ui/                   # icon__ui__*.svg (Tabler, Lucide)
├── illustrations/            # illustration__*.svg / .png
│   ├── undraw/
│   ├── opendoodles/
│   ├── humaans/
│   ├── openpeeps/
│   └── openclipart/
├── photos/                   # photo__*.jpg / .png
│   ├── unsplash/
│   ├── pexels/
│   ├── pixabay/
│   └── commons/
├── fonts/                    # (nếu cần, font kèm theo HyperFrames)
└── templates/
    └── metadata.example.json # mẫu bản metadata mới
```

Tất cả tài sản được tải về và lưu trong repo để render ngoại tuyến trên CPU (HyperFrames đọc file cục bộ, không fetch khi render — khuyến nghị của HyperFrames SKILL.md).

### 3.3 Bản metadata cho mỗi tài sản (trong `index.json`)

Các trường (id bằng tiếng Anh):

| Trường | Ý nghĩa | Ví dụ |
|---|---|---|
| `id` | tên file bỏ phần mở rộng, khóa duy nhất | `sfx__ui__click__v1` |
| `type` | loại lớn | `sfx`, `bgm`, `icon`, `illustration`, `photo`, `font` |
| `subtype` | phân cấp nhỏ | `ui`, `transition`, `tech`, `ui` |
| `tags[]` | thẻ tìm kiếm | `["click", "button", "ui"]` |
| `license` | tên giấy phép chính xác | `CC0-1.0` hoặc `Pixabay Content License` |
| `license_url` | liên kết bản quyền | `https://creativecommons.org/publicdomain/zero/1.0/` |
| `source` | tên nguồn | `kenney.nl` |
| `source_url` | liên kết trang tải | `https://kenney.nl/assets/interface-sounds` |
| `attribution_required` | true/false | `false` |
| `attribution_text` | nội dung dẫn nguồn nếu cần | `""` |
| `monetized_ok` | true/false | `true` |
| `offline_ok` | true/false | `true` |
| `api_key_needed` | true/false | `false` |
| `file` | đường dẫn trong thư viện | `sfx/sfx__ui__click__v1.wav` |
| `ext` | phần mở rộng | `wav` |
| `sha256` | (tuỳ chọn) mã kiểm tra file | `…` |
| `first_used_lesson` | bài học đầu tiên dùng tài sản | `tracks/java/L1-basics/001-hello-world` |
| `last_verified` | ngày kiểm tra bản quyền lần cuối | `2026-12-17` |
| `notes` | ghi chú rủi ro | `Java logo: xem hướng hiệu thương hiệu của Oracle` |

### 3.4 Phiên bản thư viện

- `CHANGELOG.md` ghi: thêm tài sản, thay thế file (tăng `v`), loại tài sản (lý do: bản quyền thay đổi, nhãn hiệu kháng), đổi quy ước tên.
- Khi một nguồn thay đổi bản quyền (ví dụ Simple Icons loại logo do lý do nhãn hiệu), đánh dấu tài sản liên kết là `deprecated` và tìm thay thế trước khi dùng trong bài mới.
- Mỗi bài học ghi trong `lesson.md` danh sách `assets[]` (id tham chiếu `index.json`), vì vậy biết chính xác mọi video dùng gì khi cần kháng Content ID hoặc kiểm tra bản quyền.

### 3.5 Nhật ký dẫn nguồn (`credits.md`)

Dành cho tài sản yêu cầu ghi nguồn (CC BY Incompetech, Free Music Archive, Wikimedia Commons CC BY, v.v.). Mỗi dòng:

```
- id: bgm__lofi__acoustic__v1
  lesson: tracks/java/L2-oop/003-classes
  source: Incompetech
  source_url: https://incompetech.com/music/royalty-free/index.html?fm=...
  license: CC BY 4.0
  attribution: "Music: 'Track Name' by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0"
  used_in: mô tả YouTube + caption TikTok
```

Tài sản CC0 không bắt buộc dẫn nguồn, nhưng vẫn ghi vào `index.json` để có bằng chứng nguồn nếu cần.

## 4. Đề án cụ thể cho `video-engine/library/`

1. Tạo thư mục theo mục 3.2 và file `templates/metadata.example.json`.
2. Nhập giai đoạn 1: 9 SFX Kenney (click, pop, typing, ding, error-buzz, whoosh, swoosh, riser, …) + 2–3 nền lo-fi YouTube Audio Library faixa chuẩn (không ghi nguồn) + icon Devicon cho Java/Python/Node/React/PostgreSQL/Kafka + icon Tabler cho UI + 3–5 minh họa unDraw cho cảnh code/bug/success.
3. Mỗi tài sản mới thêm vào `index.json` cùng lúc tải về; không tải asset nào không có metadata.
4. Trước khi xuất video: chạy kiểm tra tự nhiên rằng mọi `assets[]` trong `lesson.md` đều có mục trong `index.json` và `monetized_ok == true`.
5. Giữ một bản sao của trang bản quyền/giấy phép của mỗi nguồn trong `docs/specs/` hoặc chú thích liên kết, để kiểm tra sau này.

## 5. Lưu ý về nhãn hiệu logo công nghệ (trademark)

- Bản phép vecto (CC0, MIT, ISC) không cấp quyền nhãn hiệu. Logo Java đã bị Simple Icons loại do thư từ luật sư Oracle (https://github.com/simple-icons/simple-icons/issues/7378); Devicon vẫn ships Java nhưng nhãn hiệu vẫn của Oracle (chưa xác minh điều khoản cụ thể của Oracle đối với video — chưa xác minh).
- Quy tắc an toàn: dùng logo chỉ để chỉ/reference công nghệ, giữ vẽ nguyên bản, không chỉnh màu/kéo méo theo ý sendiri, không dùng làm biểu tượng chứng nhận hoặc đối tác, đọc hướng dẫn thương hiệu của mỗi chủ sở hữu trước khi xuất video sử dụng logo nhiều lần.
- Nếu cần chắc chắn (video đại diện, merch, quảng cáo trả phí), hỏi luật sư hoặc lấy logo từ press kit của chủ nhãn hiệu.

## 6. Nguồn đã trích dẫn (truy cập 2026-12-17)

Nguồn âm thanh / nhạc:
- https://kenney.nl/assets/category:Audio và các trang gói âm Kenney (interface-sounds, digital-audio, sci-fi-sounds, impact-sounds, music-jingles)
- https://creativecommons.org/publicdomain/zero/1.0/
- https://kenney.itch.io/kenney-game-assets
- https://freesound.org/help/faq/
- https://pixabay.com/service/license-summary/
- https://pixabay.com/service/terms
- https://freebiefy.com/free/sound-effects (bảng Mixkit, Pixabay)
- https://opengameart.org/
- https://support.google.com/youtube/answer/3376882
- https://youtube.com/audiolibrary
- https://incompetech.com/music/royalty-free/faq.html
- https://freemusicarchive.org/License_Guide
- https://sonilo.com/blog/comparisons/best-royalty-free-music-sites-2026
- https://mubert.com/blog/pixabay-music-licence-content-id-claims
- https://mubert.com/blog/free-music

Nguồn icon:
- https://simpleicons.org/ và https://github.com/simple-icons/simple-icons/blob/master/DISCLAIMER.md
- https://github.com/simple-icons/simple-icons/issues/7378 (Java bị loại)
- https://devicon.dev/ và https://github.com/devicon/devicon
- https://iconoop.com/devicon-icons.html
- https://tabler.io/icons và https://github.com/tabler/tabler-icons
- https://lucide.dev/ và https://github.com/lucide-icons/lucide
- https://phosphoricons.com/ và https://github.com/phosphor-icons/core
- https://nodejs.org/en/about/branding
- https://python.org/psf/trademarks/

Nguồn minh họa / ảnh:
- https://undraw.co/license
- https://opendoodles.com/ và http://creativecommons.org/publicdomain/zero/1.0/
- https://humaaans.com/
- https://openpeeps.com/
- https://openclipart.org/ và https://openclipart.org/faq
- https://unsplash.com/license
- https://help.unsplash.com/en/articles/2612315-can-i-use-unsplash-photos-for-personal-or-commercial-projects
- https://www.pexels.com/license/
- https://www.pexels.com/terms-of-service
- https://commons.wikimedia.org/wiki/Commons:Simple_media_reuse_guide

Quy tắc âm thanh:
- https://voicefinder.io/en/blog/what-is-lufs
- https://www.sounddesignrv.com/en/insights/what-lufs-to-deliver-a-video-instagram-youtube-tv-cinema
- https://inkslop.com/blog/youtube-loudness-lufs
- https://cutscore.io/blog/lufs-for-tiktok
- https://www.storycut.com/blog/best-lufs-for-tiktok-youtube-shorts
- https://vibephil.com/en/articles/youtube-audio-levels
- https://otomusu.com/en/columns/bgm-volume-balance/
- https://everysong.app/blog/how-loud-should-background-music-be
- https://stocksounds.io/guides/how-to-mix-music-under-voiceover/
- https://kudoflix.com/blog/2026/11/22/music-volume-in-videos
- https://aes.org/publications/elibrary-page/20308.pdf
- https://img.ly/glossary/audio-ducking
- https://mixider.com/blog/mix-music-under-voiceover-audio-ducking
- https://cutlia.com/en/guides/background-music-volume (nêu WCAG 2.2 1.4.7; URL chính thức tiêu chí chưa mở lại — chưa xác minh)
- https://zellahq.com/blog/how-many-sound-effects-is-too-many-in-a-video
- https://youtubesfx.com/guides/how-to-add-sound-effects-to-youtube-videos
- https://youtubesfx.com/guides/sound-effects-for-every-type-of-youtube-video
- https://www.videotto.com/blog/add-sound-effects-and-meme-edits
- https://pireel.com/en/blog/sound-effects-for-talking-head-videos
- https://raw.githubusercontent.com/cig13zs/hf-kit/main/research/knowledge/sound-design.md (phần mật độ SFX và vị trí whoosh là suy luận thực hành, chưa có nguồn chính thức gắn kèm)

## 7. Điểm chưa xác minh / cần kiểm tra sau

- Con số count icon Open Doodles/Humaaans/Open Peeps/Openclipart hiện tại: chỉ ghi con số trên trang, chưa đếm độc lập (chưa xác minh).
- URL chính thức tiêu chí WCAG 2.2 1.4.7 và văn bản chính xác: chưa mở lại trang W3C (chưa xác minh).
- Mức Content ID thực tế của faixa Pixabay và YouTube Audio Library khi xuất video code-ladder: chưa thử upload thử nghiệm (chưa xác minh).
- Điều khoản nhãn hiệu cụ thể của Oracle (Java), PostgreSQL, Kafka đối với dùng logo trong video YouTube monetized: chưa đọc từng hướng dẫn (chưa xác minh).
- Mức LUFS thực sự TikTok áp dụng: nền tảng không công bố; −14 LUFS là đề xuất cộng đồng, không phải spec (chưa xác minh).
- Tốc độ render và chất lượng TTS tiếng Việt: nằm ngoài phạm vụ file này (xem `docs/specs/2026-12-17-video-engines-research.md` và worker t1s/t1d).
