---
title: "Kiểm tra câu trả lời của AI"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/007-writing-prompts
status: recorded
scene3d: null
sources:
  - https://arxiv.org/abs/2311.05232  # khảo sát về hallucination: sai so với thực tế, sai so với thứ được đưa vào
  - https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations  # cho phép nói không biết, trích nguyên văn, tìm câu chứng minh, chạy nhiều lần; không xóa hết lỗi
  - https://arxiv.org/abs/1706.03762  # nguồn gốc dùng trong ví dụ mẫu: năm 2017, 28.4 BLEU Anh–Đức, 41.8 BLEU Anh–Pháp
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đánh dấu những chỗ dễ sai trong một câu trả lời của AI.
- Kiểm tra một chi tiết bằng nguồn ngoài qua hai câu: nguồn có thật không, nguồn có nói đúng như vậy không.
- Nhận ra nguồn bịa và nguồn thật bị trích sai.
- Viết yêu cầu để câu trả lời dễ kiểm tra hơn.

# Giải thích

Bài 003 cho biết AI có thể bịa mà giọng vẫn chắc chắn. Bài 007 giúp AI hiểu đúng ý bạn, nhưng đúng ý chưa phải là đúng sự thật. Bài này dạy cách kiểm tra mà không phải tra từng chữ.

## 1. Đánh dấu chỗ cần tra

Đọc câu trả lời một lượt với cây bút, gạch chân các loại sau:

| Loại | Ví dụ |
|---|---|
| Con số, ngày tháng | "tăng 47%", "năm 1998" |
| Tên riêng | người, tổ chức, sản phẩm |
| Nguồn | tên bài báo, tên sách, đường dẫn, câu trích |
| Câu nói chung cho tất cả | "các chuyên gia đều đồng ý", "luôn luôn" |

Đây là những chỗ có khuôn quen nên AI dễ điền bừa, và cũng là những chỗ bạn tra được.

Không cần tra hết. Chọn chi tiết mà **nếu sai thì kết luận của bạn đổ** (câu "sai thì sao?" ở bài 006). Tóm tắt để đọc chơi thì tra một hai chỗ. Con số đưa vào báo cáo thì tra hết.

## 2. Hai câu hỏi cho mỗi chi tiết

Với người viết, ta thường hỏi "người này có đáng tin không?". Với AI, câu đó không giúp được gì. Hãy đi tìm nguồn gốc của chi tiết rồi hỏi:

1. **Nguồn có thật không?** Tìm đúng tên bài, tên sách trên công cụ tìm kiếm hoặc trang của nơi xuất bản. Đừng chỉ tìm tên tác giả: tác giả có thật không có nghĩa là bài đó có thật.
2. **Nguồn có nói đúng như vậy không?** Mở ra, tìm câu nói về chi tiết đó, so từng con số và từng điều kiện.

Nhiều người dừng ở câu 1. Lỗi khó thấy nhất lại nằm ở câu 2: bài có thật, nhưng năm sai, số thuộc về chuyện khác, hoặc kết luận bị nói quá.

## 3. Ghi một trong ba kết quả

| Kết quả | Nghĩa là | Làm gì |
|---|---|---|
| **Khớp** | Nguồn có thật và nói đúng như vậy | Dùng, ghi *nguồn gốc*, không ghi "AI nói" |
| **Sai** | Nguồn nói khác | Sửa theo nguồn, rồi tra thêm các chi tiết bên cạnh |
| **Không tìm thấy** | Chưa có gì chứng minh | Bỏ đi, hoặc ghi rõ là chưa kiểm chứng |

"Không tìm thấy" không có nghĩa là chắc chắn sai. Nó nghĩa là bạn chưa có quyền dùng chi tiết đó như một sự thật.

## 4. Yêu cầu câu trả lời dễ kiểm tra

Bạn có thể đỡ việc cho mình ngay từ prompt:

- "Nếu tài liệu không có thông tin, hãy nói là không đủ thông tin."
- "Chỉ dùng tài liệu tôi đưa. Với mỗi ý, trích nguyên văn câu chứng minh. Không tìm được câu nào thì bỏ ý đó."

Bạn cũng có thể hỏi cùng một câu ba lần trong ba cuộc trò chuyện mới. Các câu trả lời mâu thuẫn là dấu hiệu nên nghi ngờ. Nhưng ba lần giống nhau chưa chứng minh được gì, vì AI có thể sai giống nhau cả ba lần.

Các cách này giảm lỗi, không xóa hết. Câu trích "nguyên văn" cũng phải dò lại trong tài liệu, vì AI có thể sửa chữ.

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một câu trả lời để kiểm tra.

## Ví dụ mẫu (I Do): bài báo có thật, chi tiết sai

Giả sử AI viết:

> Bài báo "Attention Is All You Need", công bố năm 2018, giới thiệu kiến trúc Transformer. Mô hình đạt 28.4 điểm BLEU ở bài dịch Anh–Pháp.

1. **Đánh dấu.** Tôi gạch chân: tên bài, năm 2018, Transformer, 28.4, Anh–Pháp.
2. **Nguồn có thật không?** Tôi tìm đúng tên bài trong ngoặc kép. Có trên arXiv, mã 1706.03762. Tới đây rất dễ yên tâm mà dừng lại. Tôi đi tiếp.
3. **Nguồn có nói đúng vậy không?** Tôi mở trang đó và đọc phần tóm tắt:
   - Ngày đăng đầu tiên: 12 tháng 6 năm **2017**. AI ghi 2018. *Sai.*
   - Giới thiệu Transformer. *Khớp.*
   - 28.4 BLEU là của bài dịch **Anh–Đức**. Bài dịch Anh–Pháp đạt 41.8. *Sai:* con số có thật nhưng gắn nhầm chỗ.
4. **Kết luận.** Tôi sửa cả hai chi tiết theo nguồn và ghi nguồn là bài báo.

Tôi không cần hiểu BLEU là gì (một thang chấm bản dịch máy) vẫn bắt được lỗi. Tôi chỉ cần so chữ với chữ.

## Ví dụ mẫu thứ hai (I Do): lập luận sai

AI viết: "Tăng giá 10% rồi giảm 10% thì giá trở về như cũ."

1. Không có nguồn nào để tra, vì đây là một phép tính. Tôi thử bằng số thật.
2. 100.000 đồng tăng 10% thành 110.000. Giảm 10% của 110.000 là 11.000, còn 99.000.
3. *Sai.* 10% lần sau tính trên giá đã tăng.

Với phép tính và lập luận, nguồn ngoài chính là một ví dụ số do bạn tự tính.

## Cùng làm (We Do): bản tóm tắt

Đoạn gốc bạn đưa: "Khảo sát 200 học sinh của trường cho thấy 27% dùng điện thoại hơn 3 giờ mỗi ngày."

AI tóm tắt: "Theo khảo sát, 72% học sinh Việt Nam dùng điện thoại hơn 3 giờ mỗi ngày."

1. Các chi tiết cần đánh dấu: ____ và ____.
2. So với đoạn gốc, con số ____.
3. "Học sinh Việt Nam" có đúng không? ____, vì ____.
4. Câu sửa lại: ____.

Gợi ý: lỗi thứ hai không nằm ở con số.

Đáp án: (1) "72%" và "học sinh Việt Nam". (2) Sai: gốc là 27%. (3) Không, vì khảo sát chỉ hỏi 200 học sinh của một trường. (4) "Trong 200 học sinh được khảo sát ở trường, 27% dùng điện thoại hơn 3 giờ mỗi ngày."

## Tự làm (You Do)

1. AI viết: "Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn 30%." Đánh dấu các chi tiết và viết ra bạn sẽ tìm gì ở mỗi câu hỏi.
2. Bạn tìm thấy tác giả mà AI nhắc tới, người đó có thật và đúng ngành. Bạn đã kiểm chứng xong chưa? Viết bước tiếp theo.
3. Viết prompt nhờ AI trả lời câu hỏi từ một văn bản nội quy, sao cho bạn dò lại được từng ý.
4. Hỏi một chatbot về một chủ đề bạn rành. Chọn ba chi tiết, tra và ghi: khớp, sai hay không tìm thấy.

Đáp án câu 1–3 ở câu 5–7 của `quiz.md`. Câu 4 đạt khi mỗi chi tiết có ghi nguồn bạn đã mở.

# Lỗi hay gặp

1. **"Có ghi nguồn là tin được."** AI bịa được cả nguồn. Sửa: chỉ tính là nguồn khi bạn đã mở nó ra.
2. **"Bài báo có thật, vậy là xong."** Ví dụ mẫu cho thấy bài thật vẫn đi kèm hai chi tiết sai. Sửa: luôn hỏi câu thứ hai.
3. **"Hỏi lại AI: 'Chắc không?'"** AI có thể xin lỗi rồi đổi câu đúng thành câu sai, hoặc khẳng định lại câu sai. Sửa: ra khỏi cuộc trò chuyện để tra.
4. **"Dùng AI khác để kiểm tra AI này."** Hai AI có thể học từ dữ liệu giống nhau và sai giống nhau. Dùng để tìm chỗ nghi ngờ thì được, dùng làm bằng chứng thì không. Sửa: kết luận dựa vào nguồn gốc.

# Tóm tắt

- Đánh dấu số, tên, nguồn và câu nói chung cho tất cả; ưu tiên chi tiết mà sai thì kết luận đổ.
- Hỏi hai câu: nguồn có thật không? nguồn có nói đúng như vậy không?
- Ghi khớp, sai hoặc không tìm thấy. Không tìm thấy thì không dùng như sự thật.
- Phép tính thì tự thử bằng số.
- Yêu cầu AI trích câu gốc để dễ dò lại.
- Bài tiếp theo: `009-responsible-ai-use` — câu trả lời đúng rồi, dùng và chia sẻ sao cho có trách nhiệm.
