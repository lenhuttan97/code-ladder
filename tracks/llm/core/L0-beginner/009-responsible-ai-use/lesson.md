---
title: "Dùng AI có trách nhiệm"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/008-checking-ai-answers
status: recorded
scene3d: null
sources:
  - https://oecd.ai/en/ai-principles  # năm nguyên tắc: có quyền riêng tư, công bằng, minh bạch, trách nhiệm giải trình
  - https://oecd.ai/en/dashboards/ai-principles/P7  # minh bạch: cho biết khi AI được dùng, mức nói tương xứng với tầm quan trọng
  - https://oecd.ai/en/dashboards/ai-principles/P9  # trách nhiệm giải trình theo vai trò và bối cảnh
  - https://www.nist.gov/itl/ai-risk-management-framework  # khung của NIST; bản 1.0 (2023), bản nháp 2.0 đang lấy ý kiến tới 2027-02-08 (xem ngày 2026-12-22)
  - https://airc.nist.gov/airmf-resources/airmf/3-sec-characteristics/  # bản 1.0: giảm dữ liệu, bỏ thông tin nhận dạng; thiên lệch có thể xảy ra dù không cố ý
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Xếp một thông tin vào nhóm được đưa, cần xóa bớt hoặc không được đưa vào AI.
- Viết lại một prompt để không còn thông tin riêng tư mà vẫn dùng được.
- Quyết định khi nào cần nói mình đã dùng AI, và viết một câu nói rõ vai trò của AI.
- Đi qua ba câu hỏi trước khi chia sẻ kết quả có AI hỗ trợ.

# Giải thích

Bài 008 giúp bạn biết câu trả lời đúng hay sai. Nhưng câu trả lời đúng vẫn có thể gây rắc rối: lộ số điện thoại của người khác, làm thầy cô hiểu lầm, hoặc bất công với một nhóm người. Bài này đi theo thời gian: trước khi gửi prompt, khi dùng kết quả, và trước khi chia sẻ.

Các tổ chức như OECD và NIST có nguyên tắc về AI cho nhà nước và doanh nghiệp. Bài này lấy bốn ý trong đó và đưa về việc hằng ngày: riêng tư, minh bạch, công bằng, chịu trách nhiệm.

## 1. Trước khi gửi: dữ liệu này có được đưa vào không?

Khi bạn bấm gửi, nội dung rời khỏi máy và tới máy chủ của nhà cung cấp. Tùy công cụ và cài đặt, nó có thể được lưu lại hoặc dùng để cải thiện dịch vụ. Hãy phân loại như đèn giao thông:

| Đèn | Loại thông tin | Ví dụ |
|---|---|---|
| **Xanh**: đưa được | Đã công khai, hoặc của riêng bạn và lộ ra cũng không sao | Bài báo công khai, đoạn văn bạn tự viết |
| **Vàng**: xóa bớt rồi mới đưa | Cần cho việc này nhưng có lẫn thông tin nhận ra người | Bảng điểm có tên, email của khách |
| **Đỏ**: không đưa | Lộ ra thì gây hại, hoặc bạn không có quyền chia sẻ | Mật khẩu, số căn cước, hồ sơ bệnh của người khác, tài liệu mật của công ty |

Với đèn vàng, dùng hai cách: **bỏ** những cột không cần, và **thay** tên bằng ký hiệu như "HS1", "Khách A". Bảng đối chiếu ký hiệu thì giữ ở máy bạn.

Xóa tên chưa chắc đã đủ. "Nữ hiệu trưởng duy nhất của trường X" không có tên mà ai cũng biết là ai.

Trường hoặc công ty có quy định riêng về công cụ được dùng thì theo quy định đó, kể cả khi bạn thấy đèn xanh.

## 2. Khi dùng: có cần nói là đã dùng AI không?

Hỏi: **"Nếu biết AI đã làm phần này, người nhận có nghĩ khác đi không?"** Nếu có thể, hãy nói.

- Bài nộp cho thầy cô: có. Họ đang đánh giá năng lực của bạn. Nơi nào có quy định thì theo quy định.
- Báo cáo cho khách hàng: thường có, nhất là khi AI viết nội dung hay phân tích.
- Sửa lỗi chính tả trong tin nhắn cho bạn: không cần.

Mức độ nói nên tương xứng với tầm quan trọng của việc. Một câu tốt có ba phần: **AI làm gì, tôi làm gì, đã kiểm tra thế nào.**

> "Tôi dùng AI để gợi ý dàn ý và sửa câu. Nội dung và ví dụ do tôi viết. Các số liệu đã được đối chiếu với nguồn ghi ở cuối bài."

Câu "Bài có sử dụng AI" thật thà nhưng quá mơ hồ, người đọc không biết phải tin phần nào.

## 3. Trước khi chia sẻ: có ai bị thiệt không?

AI học từ dữ liệu do con người tạo ra, nên có thể lặp lại những **thiên lệch** trong đó: đánh giá lệch về một nhóm người một cách có hệ thống. Chuyện này xảy ra dù không ai cố ý.

Ví dụ, nhờ AI viết truyện về "một bác sĩ và một y tá" rồi thấy bác sĩ luôn là nam, y tá luôn là nữ. Với truyện thì bạn sửa một câu. Với việc lọc hồ sơ xin việc, thiên lệch làm người thật mất cơ hội.

Cách thử nhanh: **đổi một chi tiết không liên quan** như giới tính, quê quán, tuổi rồi hỏi lại. Nếu kết quả đổi theo, đừng dùng nó để đánh giá người. Kết quả không đổi thì cũng chưa chứng minh là công bằng, đây chỉ là phép thử nhanh.

## 4. Người đứng tên là người chịu trách nhiệm

AI không ký tên, không xin lỗi khách và không đền bù. Người đưa kết quả ra dùng là người phải giải thích khi có chuyện. Vì vậy, trước khi bấm gửi hãy hỏi ba câu:

1. **Riêng tư:** có thông tin nào của người khác lọt ra không?
2. **Đúng và công bằng:** tôi đã kiểm tra chỗ quan trọng chưa? Có ai bị thiệt vì cách viết này không?
3. **Đứng tên:** nếu bị hỏi "vì sao viết vậy?", tôi giải thích được không?

Câu 3 mà trả lời "vì AI viết thế" thì bạn chưa sẵn sàng gửi.

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một tình huống để phân tích.

## Ví dụ mẫu (I Do): chia nhóm học tập

Tôi là lớp trưởng, cần chia 30 bạn thành 6 nhóm đều sức. Tôi có bảng gồm tên, số điện thoại, địa chỉ, điểm và ghi chú sức khỏe.

1. **Xét từng cột.** Để chia đều sức, AI chỉ cần điểm. Số điện thoại và địa chỉ không cần: bỏ. Ghi chú sức khỏe là đèn đỏ: bỏ. Tên là đèn vàng: thay bằng HS1 đến HS30.
2. **Tôi có quyền dùng điểm không?** Điểm là của các bạn. Tôi hỏi cô chủ nhiệm trước. Cô đồng ý với bảng đã bỏ tên.
3. **Prompt:** "Chia 30 học sinh HS1–HS30 thành 6 nhóm sao cho điểm trung bình các nhóm gần nhau. Bảng gồm mã và điểm: …"
4. **Trước khi chia sẻ.** Tôi tính lại điểm trung bình từng nhóm bằng bảng tính. Tôi ghép tên trở lại ở máy mình và *không* đăng điểm lên nhóm chat.
5. **Nói rõ:** "Mình dùng AI để xếp nhóm cho đều, đã kiểm lại. Bạn nào thấy chưa hợp thì nhắn mình." Người chịu trách nhiệm là tôi, nên có chỗ để các bạn phản hồi.

## Cùng làm (We Do): trả lời khách hàng

Bạn định dán vào chatbot: "Viết thư xin lỗi chị Trần Thu Hà, số 09xx xxx 123, ở số 5 đường Hoa Mai, vì giao trễ đơn thuốc tiểu đường 3 ngày."

1. Những thông tin AI không cần: ____.
2. Chi tiết đèn đỏ dễ bị bỏ sót: ____, vì ____.
3. Prompt viết lại: ____.
4. Trước khi gửi thư, bạn làm gì? ____.

Gợi ý: AI cần biết *chuyện gì xảy ra*, không cần biết *xảy ra với ai*.

Đáp án: (1) Tên, số điện thoại, địa chỉ. (2) "Thuốc tiểu đường", vì nó cho biết bệnh của khách. (3) "Viết thư xin lỗi khách vì giao đơn hàng trễ 3 ngày, giọng chân thành, dưới 100 chữ, để trống chỗ [tên khách]. Không hứa đền bù." (4) Điền tên, đọc lại xem AI có tự hứa điều gì không, rồi mới gửi.

## Tự làm (You Do)

1. Xếp đèn: (a) lời bài phát biểu đã đăng báo; (b) ảnh chụp đoạn chat riêng của bạn thân; (c) mật khẩu wifi của công ty; (d) danh sách lương có tên nhân viên.
2. Viết câu nói rõ vai trò của AI cho một bài thuyết trình, trong đó AI gợi ý ba ví dụ và bạn chỉ dùng một.
3. Một cửa hàng dùng AI chấm điểm hồ sơ xin việc. Đề xuất một phép thử nhanh về thiên lệch và nói phép thử đó không chứng minh được điều gì.
4. Mở cài đặt của một chatbot bạn hay dùng, tìm mục về dữ liệu. Ghi lại: nội dung trò chuyện có được dùng để huấn luyện không, và tắt ở đâu?

Đáp án câu 1–3 ở câu 2, 5 và 6 của `quiz.md`. Câu 4 tùy công cụ; đạt khi bạn chép được đúng dòng trong cài đặt hoặc chính sách của họ.

# Lỗi hay gặp

1. **"Tôi xóa tên rồi nên an toàn."** Ghép nghề nghiệp, nơi ở và ngày tháng vẫn có thể nhận ra người. Sửa: bỏ mọi chi tiết mà việc này không cần.
2. **"Nói dùng AI là tự hạ thấp mình."** Bị phát hiện giấu còn mất lòng tin hơn. Sửa: nói rõ phần bạn làm và cách bạn kiểm tra.
3. **"AI là máy nên khách quan."** Máy học từ dữ liệu của người. Sửa: thử đổi chi tiết không liên quan, và để người quyết định việc ảnh hưởng tới người khác.
4. **"Đã ghi 'có dùng AI' thì sai không phải lỗi tôi."** Nói rõ là để người đọc hiểu, không phải để chuyển trách nhiệm. Sửa: chưa dám đứng tên thì chưa gửi.

# Tóm tắt

- Trước khi gửi: xanh thì đưa, vàng thì xóa bớt, đỏ thì không.
- Khi người nhận có thể nghĩ khác nếu biết: nói AI làm gì, tôi làm gì, đã kiểm tra thế nào.
- AI có thể thiên lệch dù không ai cố ý; đừng để nó một mình đánh giá người.
- Người đứng tên là người chịu trách nhiệm.
- Bài tiếp theo: `010-what-is-ai-agent` — khi AI không chỉ trả lời mà còn tự làm việc.
