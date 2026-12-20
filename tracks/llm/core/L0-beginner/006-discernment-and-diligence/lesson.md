---
title: "Discernment và Diligence: đánh giá và chịu trách nhiệm"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/005-description-and-prompting
status: draft
scene3d: null
sources:
  - tài liệu AI Fluency "Diligence" (summary 1.8)  # Rick Dakan, Joseph Feller và Anthropic, 2025, CC BY-NC-SA 4.0, file trong myBooks/llm/anthropic-ai-fluency/
  - tài liệu AI Fluency "Key Terminology Cheat Sheet" và "vocabulary cheat sheet" (mục Discernment, Diligence, Bias)  # cùng tác giả và giấy phép
license_note: Bài này diễn giải lại tài liệu CC BY-NC-SA 4.0 của Rick Dakan, Joseph Feller và Anthropic, nên giữ cùng giấy phép CC BY-NC-SA 4.0. Các ví dụ trong bài là ví dụ mới của track.
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phân biệt ba cách đánh giá: đánh giá sản phẩm, đánh giá quá trình, đánh giá hành vi.
- Dùng một danh sách kiểm chứng để đánh giá một câu trả lời của AI trước khi dùng.
- Kể ba mặt của Diligence: cẩn trọng khi tạo, minh bạch, cẩn trọng khi triển khai (đưa kết quả ra dùng hoặc chia sẻ).
- Quyết định có cần nói rõ việc dùng AI hay không trong một tình huống cụ thể.

# Giải thích

Ở bài 005 bạn đã nói với AI rõ hơn. Hai năng lực cuối của 4D là về *sau khi AI trả lời*: bạn đánh giá kết quả (Discernment) và chịu trách nhiệm về những gì bạn làm với nó (Diligence).

## 1. Discernment: ba thứ để đánh giá

Theo tài liệu, Discernment là suy nghĩ và đánh giá một cách có phê phán về đầu ra, quá trình, hành vi và tương tác với AI. Có ba đối tượng:

| Đánh giá | Hỏi gì | Ví dụ |
|---|---|---|
| Sản phẩm (product) | Kết quả có chính xác, phù hợp, mạch lạc, liên quan không? | Số liệu trong bản tóm tắt có đúng bài gốc không? |
| Quá trình (process) | AI đi tới kết quả thế nào? Có lỗi logic, bỏ sót, bước suy luận sai không? | Phép tính nhiều bước có sai giữa chừng không? |
| Hành vi (performance) | Cách AI giao tiếp với bạn có hiệu quả không? | Nó trả lời quá dài hay quá chung chung so với nhu cầu? |

Hãy tưởng tượng bạn là giáo viên chấm bài. Bạn không chỉ nhìn đáp án cuối (sản phẩm), mà còn xem các bước giải (quá trình) và cách trình bày (hành vi).

## 2. Danh sách kiểm chứng nhanh

Trước khi dùng một câu trả lời của AI, thử năm câu hỏi:

1. Có chi tiết nào kiểm tra được không (tên, số, ngày, đường dẫn, trích dẫn)? Kiểm tra từng cái bằng nguồn đáng tin.
2. Câu trả lời có khớp với tài liệu gốc bạn đưa vào không?
3. Có bước suy luận hoặc tính toán nào cần kiểm tra lại không?
4. Có thiên lệch (bias) nào không? Tài liệu định nghĩa bias là các mẫu hình có hệ thống trong đầu ra, bất công ủng hộ hoặc gây bất lợi cho một nhóm hoặc quan điểm, thường phản ánh dữ liệu huấn luyện.
5. Cách AI trả lời có phù hợp nhu cầu của tôi không? Nếu chưa, chỉnh prompt (bài 005) và hỏi lại.

## 3. Diligence: ba mặt của sự cẩn trọng

Theo tài liệu, Diligence là chịu trách nhiệm về những gì chúng ta làm với AI và cách chúng ta làm.

- **Cẩn trọng khi tạo** (creation diligence): suy nghĩ về hệ thống AI nào bạn dùng và tương tác với nó thế nào, ví dụ không dán thông tin nhạy cảm của người khác vào chatbot.
- **Minh bạch** (transparency diligence): trung thực về vai trò của AI trong công việc với tất cả những người cần biết.
- **Cẩn trọng khi triển khai** (deployment diligence): chịu trách nhiệm kiểm chứng và đứng ra bảo đảm cho những kết quả bạn dùng hoặc chia sẻ.

Mỗi bối cảnh (cá nhân, học tập, công việc) có kỳ vọng khác nhau về việc công khai và kiểm chứng. Ví dụ: bài nộp ở trường thường có quy định riêng về việc dùng AI; hãy đọc quy định đó.

# Ví dụ

## Ví dụ mẫu (I Do): kiểm chứng một câu trả lời

Bạn nhờ chatbot tóm tắt một bài báo 2 trang, và nó đưa ra: "Theo bài báo, 72% học sinh dùng điện thoại hơn 3 giờ mỗi ngày."

Cách nghĩ, từng bước:

1. Chi tiết kiểm tra được: con số 72%. Hãy tìm trong bài gốc.
2. Tìm thấy: bài ghi 27%. Chatbot đã đảo hai chữ số.
3. Đánh giá sản phẩm: sai. Dùng nguyên văn bản tóm tắt sẽ truyền đi một con số sai.
4. Việc cần làm: sửa số liệu, và đọc lại các con số khác trong bản tóm tắt.

Vì sao phải kiểm chứng từng con số? Bài 003 đã nói: mô hình tạo câu nghe hợp lý, không tự kiểm tra sự thật.

## Cùng làm (We Do): điền vào chỗ trống

Bạn nộp một bài luận có phần ý tưởng do AI gợi ý. Quy định của lớp: "Phải ghi rõ nếu có dùng công cụ AI."

1. Đây là mặt ____ của Diligence.
2. Việc nên làm: ____ một dòng nói rõ bạn đã dùng AI vào việc gì.
3. Người chịu trách nhiệm về nội dung cuối cùng của bài luận là ____.

Gợi ý: nhớ ba mặt của Diligence ở mục 3, và hỏi "ai ký tên vào bài?".

Đáp án: (1) minh bạch; (2) ghi (hoặc thêm); (3) bạn.

## Tự làm (You Do)

1. Chatbot trả lời: "Hà Nội là thủ đô của Việt Nam từ năm 1010 đến nay, không gián đoạn." Liệt kê hai chi tiết cần kiểm chứng và nguồn bạn sẽ dùng.
2. Một bạn dán danh sách điện thoại và địa chỉ của cả lớp vào chatbot để nhờ xếp nhóm. Nêu vấn đề về Diligence.
3. Bạn dùng AI viết nháp email gửi thầy cô và gửi luôn không đọc lại. Nêu hai lỗi về Discernment và Diligence.
4. Viết một câu minh bạch ngắn cho bài nộp, nói rõ AI giúp phần nào và bạn làm phần nào.

Đáp án gợi ý:

1. Hai chi tiết: năm 1010 (năm dời đô về Thăng Long) và cụm "không gián đoạn" (kinh đô từng đặt ở nơi khác trong lịch sử, ví dụ Huế thời nhà Nguyễn). Nguồn: sách giáo khoa lịch sử hoặc bách khoa toàn thư đáng tin.
2. Vấn đề về cẩn trọng khi tạo: dán thông tin cá nhân của người khác vào chatbot khi chưa được phép.
3. Về Discernment: không đọc và đánh giá nội dung. Về Diligence: gửi đi mà không đứng ra bảo đảm cho nó.
4. Ví dụ: "Tôi dùng AI gợi ý dàn ý; nội dung và nguồn dẫn do tôi tự viết và kiểm tra." Đáp án mở.

# Lỗi hay gặp

Mỗi mục là một hiểu lầm có thật, theo thứ tự: nghĩ sai, vì sao sai, cách nghĩ đúng.

1. **"AI nói thì đúng, không cần kiểm."** Mô hình có thể sai rất tự tin (bài 003). Kiểm tra các chi tiết quan trọng.
2. **"Kiểm tra mọi thứ là mất thời gian."** Không cần kiểm hết. Hãy kiểm những chi tiết khó thay thế và hậu quả lớn: số liệu, tên riêng, trích dẫn, lời khuyên y tế hoặc pháp lý.
3. **"Chỉ cần nhìn kết quả cuối."** Có thể đáp án cuối đúng nhưng bước giữa sai. Với phép tính hoặc lập luận, hãy xem cả quá trình.
4. **"Dùng AI là chuyện riêng, không cần nói."** Nhiều nơi có quy định riêng. Minh bạch với người cần biết giữ niềm tin, và là cách bảo vệ chính bạn.
5. **"AI viết thì AI chịu trách nhiệm."** Người đưa kết quả ra dùng hoặc chia sẻ là người chịu trách nhiệm. Bạn đứng ra bảo đảm cho nó.

# Tóm tắt

- Discernment: đánh giá sản phẩm (đúng, hợp), quá trình (các bước), hành vi (cách AI giao tiếp).
- Danh sách kiểm chứng: chi tiết kiểm tra được, khớp tài liệu gốc, suy luận, thiên lệch, hợp nhu cầu.
- Diligence: cẩn trọng khi tạo, minh bạch, cẩn trọng khi triển khai.
- Bạn là người chịu trách nhiệm cho những gì bạn dùng và chia sẻ.
- Bài tiếp theo: `007-project-ai-study-buddy` — áp dụng cả 4D để học một chủ đề cùng chatbot.
