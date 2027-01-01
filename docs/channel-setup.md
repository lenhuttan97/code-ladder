# Mở kênh YouTube, TikTok và Facebook Page

Cập nhật: 2027-01-01. Tên nút trên từng nền tảng có thể đã đổi.
Mục ghi "(chưa xác minh)" cần kiểm tra lại trước khi dựa vào.

## 1. Chuẩn bị chung

- [ ] Đăng ký tên và handle ở mục 7 trên TikTok và Facebook (YouTube đã có).
- [ ] Tạo một Gmail riêng cho kênh, bật xác thực 2 lớp, lưu mã dự phòng ở nơi an toàn, không lưu trong repo.
- [ ] Dùng số điện thoại Việt Nam chính chủ: theo Nghị định 147/2024, [tài khoản phải xác thực mới được đăng bài, bình luận, livestream](https://vov.vn/xa-hoi/tu-hom-nay-nguoi-dung-mxh-phai-xac-thuc-moi-duoc-dang-bai-binh-luan-post1144421.vov).
- [ ] Lấy video và avatar từ máy đã render (`video-engine/` là repo riêng, chỉ nằm trên máy đó hoặc ổ ngoài).
- [ ] Duyệt các video sẽ đăng (trạng thái trong `INDEX.md`).
- [ ] Chép mô tả kênh ở mục 7.

| Ảnh | Kích thước | Ghi chú |
|---|---|---|
| Avatar | PNG 800×800, xuất từ `avatar.svg` | chừa lề vì ảnh bị cắt tròn |
| Banner YouTube | 2048×1152 (chưa xác minh) | đặt chữ ở giữa |
| Cover Facebook | 1640×624 (gợi ý); [tối thiểu 400×150](https://www.facebook.com/help/125379114252045) | không đặt chữ bên trái vì avatar che |

## 2. YouTube (video dài và Shorts)

- [x] Đăng nhập, mở <https://www.youtube.com/channel_switcher>, bấm **Create a new channel**, nhập tên, handle và ảnh. Cách này [tạo Brand Account](https://support.google.com/youtube/answer/1646861), sau này thêm được người quản lý.
- [ ] Mở <https://studio.youtube.com>, vào **Settings > Channel > Features > Verify phone number** để [mở khóa thumbnail riêng và video trên 15 phút](https://support.google.com/youtube/answer/171664?hl=en).
- [ ] Mở khóa link bấm được trong mô tả video và [ghim comment](https://support.google.com/youtube/answer/6000964): **Settings > Channel > Feature eligibility**, xác minh số điện thoại, rồi mở **Advanced features** bằng video hoặc giấy tờ ([duyệt thường mất 24 giờ](https://support.google.com/youtube/answer/9891124)). Chỉ chủ kênh chính làm được; Brand Account có thể báo "Advanced YouTube features aren't available for this account".
- [ ] Gắn link web vào hồ sơ kênh: **Customization > Profile > Links > Add link**, rồi **Publish**. [Link đầu tiên hiện cạnh nút đăng ký](https://support.google.com/youtube/answer/2972003).
- [ ] Điền mô tả, banner, email liên hệ.
- [ ] Ở mặc định upload, chọn tiếng Việt, danh mục Education, "Not made for kids".
- [ ] Tạo mỗi track một playlist: `llm/core`, `python/core`.

## 3. TikTok (video ngắn)

- [ ] Đăng ký bằng email của kênh, xác minh số điện thoại, bật xác minh 2 bước.
- [ ] Giữ tài khoản cá nhân. Tài khoản Business [không dùng được kho nhạc thường](https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/commercial-use-of-music-on-tiktok).
- [ ] Điền tên, avatar, bio. Ô link web có thể chưa hiện với tài khoản mới (chưa xác minh).
- [ ] Đăng và hẹn giờ từ máy tính qua <https://www.tiktok.com/tiktokstudio>.

## 4. Facebook Page

- [ ] Bật xác thực 2 lớp cho Facebook cá nhân trước: mất tài khoản này là mất quyền vào Page.
- [ ] Mở <https://www.facebook.com/pages/create>, nhập tên, chọn danh mục Education, thêm avatar và cover.
- [ ] Điền bio, link web, link YouTube và TikTok; đặt username trùng handle.
- [ ] Thêm một người tin cậy có toàn quyền để dự phòng.
- [ ] Đăng và hẹn giờ qua <https://business.facebook.com>: video ngắn làm Reels, video dài đăng link YouTube.

## 5. Mỗi lần đăng video

- [ ] Video đã được duyệt.
- [ ] YouTube: tải kèm file `.srt`, thumbnail, thêm vào playlist của track.
- [ ] Mô tả YouTube: chỉ người xem tới link web trên trang kênh. Khi đã có Advanced features thì dán link thẳng tới bài: chạy `npm run link -- <group>/<track>/<nnn>` trong `web/`.
- [ ] Shorts tối đa 3 phút (chưa xác minh). Video ngắn của dự án có thể dài tới 5 phút; bản quá giới hạn không thành Shorts.
- [ ] Xét nhãn AI (mục 6).
- [ ] Ghim comment. YouTube: trên trang xem video, **⋮ > Pin** (cần Advanced features; chưa có thì cứ đăng comment thường). TikTok: trong app, nhấn giữ comment > **Pin comment**.
- [ ] Sau khi đăng, điền `video.youtube` hoặc `video.tiktok` trong front matter của bài rồi deploy lại web.

Lịch gợi ý: đăng `llm/core` 001–003 khi mở kênh, sau đó mỗi tuần 2 video dài và 3–4 video ngắn.

## 6. Nhãn AI, bản quyền và kiếm tiền

- **Nhãn AI trên YouTube:** [bắt buộc với nội dung AI trông như thật](https://support.google.com/youtube/answer/14328491); nội dung không giống thật, như hoạt hình, thì không. Trang này không nói rõ về giọng TTS.
- **Nhãn AI trên TikTok:** nên bật cho an toàn; chưa đọc được [quy định hiện hành](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content).
- **Giọng đọc:** kiểm tra giấy phép thương mại của model và giọng VieNeu-TTS trước khi bật kiếm tiền.
- **Kiếm tiền YouTube:** từ 01/02/2027, ngưỡng cho người mới có thể tăng lên 8.000 giờ xem trong 365 ngày hoặc 20 triệu view Shorts trong 90 ngày. Mới thấy qua kết quả tìm kiếm, cần đọc [bài gốc](https://support.google.com/youtube/blog/451804019/updates-to-the-youtube-partner-program-new-earning-opportunities-changes-to-eligibility).

## 7. Tên và mô tả kênh

- **Tên hiển thị:** `Code Ladder`, khớp với intro video đang gõ `./code-ladder`.
- **Handle:** `@codeladdervn` trên cả 3 nền tảng (TikTok và Facebook: chưa kiểm tra còn trống).
- **Kênh YouTube:** <https://www.youtube.com/@codeladdervn>

**YouTube**

```text
Mình tự học lập trình từ con số 0, học đến đâu làm video đến đó.

Trước mắt kênh có AI, Python và Git, rồi mở rộng dần theo những gì mình học tiếp. Bạn chưa biết gì về lập trình cũng xem được, cứ mở playlist và xem từ bài đầu.

Mình có dùng AI để soạn bài nên có thể có chỗ sai. Bạn thấy thì comment, mình sửa.
```

**TikTok**

```text
Tự học lập trình từ con số 0
Học đến đâu, làm video đến đó
AI • Python • Git
```

**Facebook Page**

```text
Mình tự học AI và lập trình từ con số 0, học đến đâu làm video đến đó.
```

### Playlist YouTube

Mỗi track một playlist. Chế độ **Public**, thứ tự video theo số bài, ngôn ngữ tiếng Việt.

**`llm/core`**

```text
AI cơ bản: học AI từ con số 0
```

```text
Bạn đã dùng thử chatbot và muốn hiểu AI hoạt động ra sao? Playlist này đi từ AI tạo sinh là gì, LLM trả lời thế nào, vì sao nó hay sai, tới cách viết prompt, kiểm tra câu trả lời, AI agent và MCP.

Không cần biết lập trình. Các bài nối tiếp nhau, nên xem từ bài 1.

Bài đọc và câu hỏi ôn tập: xem link ở trang chủ kênh.
```

**`python/core`**

```text
Python cơ bản: học Python từ con số 0
```

```text
Học Python từ bước cài đặt và chạy chương trình đầu tiên, rồi tới kiểu dữ liệu, chuỗi, điều kiện, vòng lặp, danh sách và hàm. Giữa chừng có project nhỏ để bạn tự làm, như trò chơi đoán số.

Chưa từng viết code cũng học được. Các bài nối tiếp nhau, nên xem từ bài đầu.

Bài đọc, code mẫu và câu hỏi ôn tập: xem link ở trang chủ kênh.
```

## 8. Bài đăng: llm/core 001

Viết theo kịch bản và phụ đề của hai video (dài 9:35, ngắn 1:08).
Thay `<LINK_PLAYLIST>`, `<LINK_YOUTUBE>` trước khi đăng.

Thứ tự đăng:

- [ ] Duyệt hai video (`PLAN-youtube.md` và `PLAN-tiktok.md` còn `waiting-Q`).
- [ ] Web đã chạy: cuối video dài nói "phần bài đọc và câu hỏi ôn tập có trong mô tả".
- [ ] Đăng video dài lên YouTube trước: video ngắn nói "bản đầy đủ có trong mô tả và bình luận".
- [ ] Đăng video ngắn lên TikTok và Facebook Reels.
- [ ] Nếu đăng Shorts: dùng mô tả TikTok, thay câu "Bản đầy đủ: tìm…" bằng "Xem video đầy đủ trên kênh", rồi gắn video dài vào **Related video**.

### YouTube (video dài)

**Tiêu đề**

```text
AI tạo sinh là gì? Vì sao hỏi 2 lần ra 2 câu trả lời | AI cơ bản #1
```

**Chữ trên thumbnail**

```text
Hỏi 2 lần, ra 2 câu?
```

**Mô tả** (mốc thời gian chỉ đúng với bản render 9:35; render lại thì kiểm tra lại)

```text
AI tạo sinh là gì, và vì sao hỏi cùng một câu hai lần lại ra hai câu trả lời? Vì AI chấm xác suất cho từng mẩu chữ rồi chọn, có lúc bằng cách bốc thăm.

Xem xong, bạn sẽ hiểu các chatbot như ChatGPT viết câu trả lời ra sao, và vì sao chúng nói rất trôi chảy mà vẫn sai. Video dành cho người mới, không cần biết lập trình. Giữa các phần có câu hỏi nhỏ, bấm dừng và thử tự trả lời nhé.

Bài đọc và câu hỏi ôn tập: vào kênh @codeladdervn, bấm link web cạnh nút đăng ký, chọn bài "AI tạo sinh là gì".
Playlist AI cơ bản: <LINK_PLAYLIST>

NỘI DUNG
0:00 Hỏi AI hai lần, ra hai câu trả lời
0:33 AI là gì? Máy học mẫu từ dữ liệu
2:12 AI lọc thư rác bằng xác suất và ngưỡng
3:16 AI chọn chữ kế tiếp như thế nào
3:53 Vì sao hỏi hai lần ra hai kiểu
4:43 AI tạo sinh khác AI truyền thống thế nào
5:55 LLM là gì? Cách chatbot viết từng chữ
6:35 Vì sao AI bùng nổ: transformer, dữ liệu, GPU
7:44 Vì sao AI vẫn trả lời sai
8:24 Cách dùng AI an toàn hơn
8:51 Ôn tập và tóm tắt

Bài sau: một LLM đọc chữ thế nào, và vì sao nó viết ra từng chữ một.

Nguồn tham khảo:
• Google Cloud: What is Artificial Intelligence (AI)?
• Google for Developers: Machine Learning Crash Course
• Vaswani và cộng sự (2017): Attention Is All You Need, arXiv 1706.03762
• Microsoft: Generative AI for Beginners (GitHub)

Các con số xác suất trong video là số minh hoạ. Mình dùng AI để hỗ trợ soạn nội dung và tạo giọng đọc. Bạn thấy chỗ nào sai thì comment giúp mình nhé.

#AI #AItaosinh #hocAI
```

**Comment ghim**

```text
Đố bạn: AI viết tiếp câu "Cuối tuần mình đi ___" và chấm biển 60%, núi 30%, bảo tàng 10%. Bốc thăm 100 lần thì khoảng mấy lần ra "bảo tàng"? Nếu nó luôn lấy số cao nhất thì mấy lần?
```

### TikTok (video ngắn)

**Tiêu đề / chữ trên ảnh bìa**

```text
AI luôn chọn đáp án cao nhất?
```

**Mô tả**

```text
Hỏi AI một câu hai lần mà ra hai câu trả lời? Có lúc nó bốc thăm từng chữ đấy 🎲 Mà nó tự tin 99% thì vẫn sai được như thường. Bản đầy đủ: tìm @codeladdervn trên YouTube, bài "AI tạo sinh là gì". #AI #AItaosinh #hocAI #congnghe
```

**Comment ghim**

```text
AI tạo sinh khác AI lọc thư rác chỗ nào, và vì sao mấy năm nay nó bùng nổ? Mình nói kỹ trong bản gần 10 phút trên YouTube, kênh @codeladdervn.
```

### Facebook (Reels, video ngắn)

**Tiêu đề**

```text
AI luôn chọn đáp án cao nhất? Sai rồi nhé!
```

**Mô tả**

```text
Bạn viết "Hôm nay trời rất ___" rồi nhờ AI viết tiếp. Nó chấm điểm từng chữ, ví dụ: đẹp 45%, nóng 25%, lạnh 20%, mưa 8%, bàn 2%.

Nếu luôn lấy số cao nhất, lần nào nó cũng viết "đẹp". Nếu bốc thăm theo điểm, có lúc nó viết "nóng" hoặc "lạnh". Vì vậy hỏi cùng một câu hai lần, bạn có thể nhận hai câu trả lời khác nhau.

Mấy con số đó là AI tự ước lượng, nên nó tự tin 99% mà vẫn sai được.

Có lần nào AI trả lời bạn rất chắc chắn mà sai bét không? Kể mình nghe với.

Link video đầy đủ ở bình luận đầu tiên.

#AI #AItaosinh #hocAI
```

**Comment đầu tiên**

```text
Video đầy đủ: <LINK_YOUTUBE>
Bài đọc và câu hỏi ôn tập: https://code-ladder-sable.vercel.app/llm/core/001-what-is-generative-ai
```

## 9. Viết bài đăng cho các bài còn lại

Mục 8 (`llm/core` 001) là mẫu đã được Q duyệt ngày 2027-01-01. Bài tiếp theo: `llm/core` 002.

1. Đọc kịch bản trong `video-engine/` (có thể nằm ở ổ ngoài): `productions/<group>/<track>/<nnn>-<slug>/STORYBOARD-<fmt>.md` và file `.srt` trong `out/`. Không viết chỉ dựa vào `lesson.md`.
2. Tiêu đề YouTube: từ khóa người ta hay tìm đứng đầu, rồi câu gây tò mò, rồi `| AI cơ bản #<n>`. Kèm một câu ngắn cho thumbnail.
3. Mô tả YouTube: câu đầu chứa từ khóa và trả lời luôn; đoạn hai nói người xem nhận được gì; mốc thời gian lấy từ `.srt` và file dựng; nguồn ghi bằng tên.
4. Chưa có Advanced features thì mô tả YouTube không có link ngoài, chỉ người xem tới link web trên trang kênh.
5. TikTok và Facebook: viết theo video ngắn, trỏ về `@codeladdervn`. Facebook để link ở comment đầu tiên.
6. Comment YouTube là một câu đố chưa có đáp án trong video.
7. Giọng văn: xưng "mình", câu thường ngày, rà bằng skill `humanizer`.

| Bài | Bài đăng đã soạn | YouTube | TikTok | Facebook |
|---|---|---|---|---|
| `llm/core` 001 | xong | chưa ghi link | chưa ghi link | chưa ghi link |
