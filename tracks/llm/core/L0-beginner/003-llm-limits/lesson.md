---
title: "Giới hạn của LLM"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/002-how-llm-works
status: draft
scene3d: null
sources:
  - tài liệu AI Fluency "DD1 Handout: Overview of Generative AI" và "AI Fluency Key Terminology Cheat Sheet"  # Rick Dakan, Joseph Feller và Anthropic, 2025, CC BY-NC-SA 4.0, file trong myBooks/llm/anthropic-ai-fluency/
  - AI Engineering (Chip Huyen), 1st ed., ch. 2  # đọc thêm: các hạn chế của mô hình nền tảng; chưa đối chiếu số trang
license_note: Bài này diễn giải lại tài liệu CC BY-NC-SA 4.0 của Rick Dakan, Joseph Feller và Anthropic, nên giữ cùng giấy phép CC BY-NC-SA 4.0.
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kể bốn giới hạn chính của LLM: mốc kiến thức (knowledge cutoff), hallucination, giới hạn cửa sổ ngữ cảnh (context window), yếu ở toán và suy luận phức tạp.
- Nhận ra giới hạn nào đang xảy ra trong một tình huống cụ thể.
- Chọn một cách giảm rủi ro phù hợp cho mỗi giới hạn (đưa thông tin vào, kiểm chứng, chia nhỏ việc, dùng công cụ).
- Giải thích vì sao câu trả lời nghe tự tin không có nghĩa là đúng.

# Giải thích

Ở bài 002 bạn đã biết LLM học bằng cách đoán chữ kế tiếp từ dữ liệu huấn luyện, và sau huấn luyện nó không tự học thêm. Từ đó suy ra nhiều giới hạn. Biết chúng không phải để nghi ngờ mọi thứ, mà để biết lúc nào cần kiểm tra thêm.

## 1. Mốc kiến thức (knowledge cutoff)

**Mốc kiến thức** là thời điểm mà sau đó mô hình không còn kiến thức tích hợp sẵn về thế giới, vì dữ liệu huấn luyện dừng ở đó.

Hãy tưởng tượng một người đi khảo sát xa trong sáu tháng, không có điện thoại. Về nhà, người đó không biết tin tức của sáu tháng qua, dù rất giỏi chuyện trước đó. Mô hình cũng vậy.

Cách giảm rủi ro: nếu việc phụ thuộc vào thông tin mới (giá, tin tức, quy định), hãy đưa thông tin mới vào cuộc trò chuyện hoặc dùng công cụ cho phép tra cứu.

## 2. Hallucination: nói sai nhưng nghe rất thuyết phục

**Hallucination** là lỗi khi AI nói một điều nghe hợp lý một cách tự tin, nhưng thực ra sai.

Nguyên nhân gốc nằm ở bài 002: mô hình đoán chữ kế tiếp "nghe hợp lý", không có bước tự kiểm tra sự thật. Khi không có đủ thông tin, nó vẫn có thể đoán ra một câu trơn tru. Ví dụ: hỏi về một bài báo khoa học không tồn tại, nó có thể bịa ra tên tác giả và số trang nghe rất thật.

Cách giảm rủi ro: kiểm chứng các chi tiết có thể kiểm tra được (tên, số liệu, đường dẫn, trích dẫn) bằng nguồn đáng tin; đưa tài liệu thật vào và yêu cầu dựa trên tài liệu đó. Kỹ thuật kết nối mô hình với nguồn kiến thức bên ngoài để giảm sai gọi là RAG (retrieval augmented generation).

## 3. Cửa sổ ngữ cảnh (context window)

**Cửa sổ ngữ cảnh** là lượng thông tin mô hình xem xét cùng một lúc, gồm cả lịch sử trò chuyện và tài liệu bạn đưa. Nó có giới hạn tối đa, khác nhau ở mỗi mô hình.

Hãy tưởng tượng một chiếc bàn làm việc có kích thước cố định. Tài liệu càng nhiều thì càng khó đặt hết lên bàn. Khi quá giới hạn, một phần thông tin sẽ không được xét tới.

Cách giảm rủi ro: chia tài liệu dài thành phần nhỏ, tóm tắt từng phần, và nhắc lại thông tin quan trọng trong yêu cầu hiện tại thay vì mong nó nhớ từ rất lâu trước đó.

## 4. Toán và suy luận phức tạp

LLM đoán chữ, không tính toán như máy tính. Với phép tính nhiều bước hoặc bài suy luận dài, nó dễ sai ở một bước giữa chừng rồi đi tiếp với giọng chắc chắn.

Cách giảm rủi ro: yêu cầu nó trình bày từng bước, kiểm tra kết quả bằng máy tính hoặc công cụ, và chia bài toán thành phần nhỏ (bài 005).

## 5. Bảng chọn cách giảm rủi ro

| Giới hạn | Dấu hiệu | Việc nên làm |
|---|---|---|
| Mốc kiến thức | Câu hỏi về "hôm nay", "mới nhất", giá, tin tức, quy định mới | Đưa thông tin mới vào, hoặc tra từ nguồn chính thức |
| Hallucination | Tên riêng, số liệu, trích dẫn, đường dẫn rất cụ thể | Kiểm chứng từng chi tiết bằng nguồn đáng tin |
| Cửa sổ ngữ cảnh | Tài liệu dài, cuộc trò chuyện dài, mô hình bỏ sót chi tiết | Chia nhỏ, tóm tắt từng phần, nhắc lại điểm quan trọng |
| Toán và suy luận | Phép tính nhiều bước, bài logic dài | Yêu cầu trình bày từng bước, kiểm tra bằng công cụ |

Bảng này dùng được như một danh sách kiểm tra: gặp việc quan trọng, hãy hỏi mình xem việc đó rơi vào hàng nào.

## 6. Khi nào ít phải lo?

Các giới hạn không có nghĩa là mọi việc đều nguy hiểm. Rủi ro thấp hơn khi:

- Bạn nhờ viết lại hoặc chỉnh giọng văn cho văn bản bạn đã có: nội dung chính nằm sẵn trong cuộc trò chuyện.
- Bạn cần gợi ý ý tưởng để tự chọn lọc: bạn là người quyết định.
- Kết quả dễ kiểm tra ngay: ví dụ bạn chạy thử đoạn mã được viết ra và thấy nó đúng hay sai.

Rủi ro cao hơn khi kết quả khó kiểm tra và hậu quả lớn: số liệu tài chính, thông tin y tế hoặc pháp lý, trích dẫn dùng trong bài nộp. Ở những chỗ đó, bước kiểm chứng của bạn (bài 006) là bắt buộc.

# Ví dụ

## Ví dụ mẫu (I Do): nhận ra giới hạn

Tình huống: bạn hỏi chatbot "Hôm nay giá vàng là bao nhiêu?" và nó trả lời một con số cụ thể.

Cách nghĩ, từng bước:

1. Thông tin này thay đổi từng ngày. Mô hình có biết "hôm nay" không? Không: nó chỉ có kiến thức tới mốc huấn luyện.
2. Vậy con số đó từ đâu? Nó đoán một con số nghe hợp lý, hoặc dùng số cũ.
3. Giới hạn xảy ra: **mốc kiến thức**, kèm nguy cơ **hallucination**.
4. Cách giảm rủi ro: tra giá từ nguồn chính thức, hoặc dán số liệu thật vào cuộc trò chuyện.

## Ví dụ mẫu thứ hai (I Do): nhiều giới hạn cùng lúc

Tình huống: bạn nhờ chatbot "tính tổng doanh thu quý này từ 40 dòng số liệu mình dán" và nó trả về một tổng cụ thể.

Cách nghĩ, từng bước:

1. Có dữ liệu mới không? Có, bạn đã dán vào, nên mốc kiến thức không phải vấn đề.
2. Việc cộng 40 số có dễ sai không? Có: đây là phép tính nhiều bước, giới hạn **toán**.
3. Dữ liệu dài có vượt giới hạn không? Với 40 dòng thường không, nhưng nếu là 4.000 dòng thì **cửa sổ ngữ cảnh** có thể là vấn đề.
4. Cách giảm rủi ro: cộng lại bằng bảng tính, hoặc chia thành các nhóm nhỏ và kiểm tra tổng từng nhóm.

Bài học: một tình huống có thể dính nhiều giới hạn. Xét từng giới hạn một thay vì chỉ nghĩ "AI có thể sai".

## Cùng làm (We Do): điền vào chỗ trống

Tình huống: bạn dán một bản hợp đồng dài 200 trang và hỏi về một điều khoản ở trang đầu. Chatbot trả lời nhầm sang điều khoản khác.

1. Bản hợp đồng dài làm tăng nguy cơ vượt ____.
2. Một cách giảm rủi ro là ____ hợp đồng thành các phần nhỏ rồi hỏi từng phần.

Gợi ý: nghĩ tới chiếc bàn làm việc có kích thước cố định ở mục 3.

Đáp án: (1) cửa sổ ngữ cảnh; (2) chia (hoặc tách) hợp đồng thành các phần nhỏ.

## Tự làm (You Do)

Với mỗi tình huống, ghi giới hạn nào xảy ra và một cách giảm rủi ro:

1. Chatbot đưa ra một đường dẫn tới bài báo, nhưng bấm vào thì trang không tồn tại.
2. Bạn nhờ tính tiền lãi kép của 5 năm với nhiều lần gửi thêm; kết quả nghe hợp lý nhưng máy tính ra số khác.
3. Bạn hỏi về quy định mới ban hành tháng trước và chatbot trả lời theo quy định cũ.
4. Cuộc trò chuyện đã rất dài; bạn hỏi lại một yêu cầu đầu cuộc trò chuyện và chatbot làm sai.

Đáp án có trong `quiz.md`.

# Lỗi hay gặp

Mỗi mục là một hiểu lầm có thật, theo thứ tự: nghĩ sai, vì sao sai, cách nghĩ đúng.

1. **"Nó trả lời rất tự tin nên chắc đúng."** Giọng tự tin chỉ là kết quả của việc đoán chữ trơn tru. Mô hình không phát tín hiệu "tôi không chắc" một cách đáng tin. Hãy kiểm chứng những chi tiết quan trọng.
2. **"Chỉ cần hỏi lại, nó sẽ tự sửa cho đúng."** Hỏi lại có thể ra câu trả lời khác, nhưng không đảm bảo đúng hơn. Cách sửa tốt hơn: đưa thông tin đúng vào, hoặc kiểm chứng bằng nguồn ngoài.
3. **"Mô hình luôn biết tin mới nhất."** Nó chỉ biết tới mốc kiến thức, trừ khi có công cụ tra cứu hoặc bạn đưa thông tin mới vào.
4. **"Tính toán cũng như viết văn, AI làm tốt như nhau."** Toán nhiều bước dễ sai giữa chừng. Dùng máy tính hoặc công cụ để kiểm tra con số quan trọng.
5. **"Nhét hết tài liệu vào một lần là xong."** Quá nhiều thông tin có thể vượt cửa sổ ngữ cảnh hoặc làm mô hình bỏ sót chi tiết. Hãy chia nhỏ và nhắc lại điểm quan trọng.

# Tóm tắt

- Mốc kiến thức: mô hình không biết gì mới sau thời điểm huấn luyện; đưa thông tin mới vào hoặc tra từ nguồn ngoài.
- Hallucination: nói sai mà nghe thuyết phục; kiểm chứng tên, số liệu, trích dẫn.
- Cửa sổ ngữ cảnh: lượng thông tin xét một lúc có hạn; chia nhỏ và nhắc lại điều quan trọng.
- Toán và suy luận phức tạp dễ sai giữa chừng; yêu cầu trình bày từng bước và kiểm tra bằng công cụ.
- Câu trả lời tự tin không có nghĩa là đúng.
- Rủi ro thấp khi viết lại văn bản có sẵn hoặc lấy ý tưởng để tự chọn; rủi ro cao khi kết quả khó kiểm tra mà hậu quả lớn.
- Việc quan trọng: tự hỏi nó rơi vào giới hạn nào rồi chọn cách giảm rủi ro tương ứng.
- Bài tiếp theo: `004-ai-fluency-4d` — khung bốn năng lực để dùng AI hiệu quả và có trách nhiệm.
