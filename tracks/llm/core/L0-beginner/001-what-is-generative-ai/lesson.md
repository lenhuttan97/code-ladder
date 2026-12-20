---
title: "AI tạo sinh là gì"
track: llm/core
level: L0
prereqs: []
status: draft
scene3d: null
sources:
  - https://arxiv.org/abs/1706.03762  # Vaswani và cộng sự, "Attention Is All You Need", 2017: bài báo giới thiệu kiến trúc transformer
  - tài liệu AI Fluency "DD1 Handout: Overview of Generative AI" và "AI Fluency Key Terminology Cheat Sheet"  # Rick Dakan, Joseph Feller và Anthropic, 2025, CC BY-NC-SA 4.0, file trong myBooks/llm/anthropic-ai-fluency/
  - AI Engineering (Chip Huyen), 1st ed., ch. 1  # đọc thêm: vì sao các mô hình nền tảng bùng nổ; chưa đối chiếu số trang
  - Hands-On Large Language Models (Alammar, Grootendorst), 1st ed., ch. 1  # đọc thêm: lịch sử ngắn của mô hình ngôn ngữ; chưa đối chiếu số trang
license_note: Bài này diễn giải lại tài liệu CC BY-NC-SA 4.0 của Rick Dakan, Joseph Feller và Anthropic, nên giữ cùng giấy phép CC BY-NC-SA 4.0.
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích bằng lời của mình AI tạo sinh khác AI truyền thống ở chỗ nào, kèm một ví dụ cho mỗi loại.
- Phân loại một việc cụ thể là việc của AI truyền thống hay của AI tạo sinh.
- Kể ba yếu tố làm AI tạo sinh bùng nổ: thuật toán (transformer, 2017), dữ liệu và sức mạnh tính toán.
- Chỉ ra ít nhất ba thứ AI tạo sinh làm được và hai thứ nó hay làm sai.

# Giải thích

Đây là bài đầu tiên của track `llm/core`, chưa cần học bài nào trước. Bậc L0 không cần biết lập trình. Mục tiêu là hiểu AI tạo sinh làm được gì, không làm được gì, rồi dùng nó có trách nhiệm.

## 1. AI tạo sinh làm một việc mà AI cũ không làm

**Trí tuệ nhân tạo** (AI) là phần mềm làm những việc mà trước đây cần con người suy nghĩ. Có hai kiểu cần phân biệt.

- **AI truyền thống** *phân tích* dữ liệu đã có. Ví dụ: đọc một email và đánh dấu "thư rác" hoặc "không phải thư rác". Kết quả là một nhãn có sẵn trong danh sách.
- **AI tạo sinh** (generative AI) *tạo ra nội dung mới*. Ví dụ: bạn mô tả việc cần viết, nó viết ra một email hoàn toàn mới.

Hãy tưởng tượng một người soát vé ở cổng rạp. Người này chỉ cần nhìn vé rồi nói "hợp lệ" hoặc "không hợp lệ": đó là AI truyền thống. Còn người viết kịch bản cho buổi diễn thì tạo ra thứ chưa từng có: đó là AI tạo sinh.

Nội dung mới ở đây không chỉ là chữ. AI tạo sinh còn tạo ảnh, âm thanh, mã chương trình. Bài này tập trung vào **mô hình ngôn ngữ lớn** (LLM, large language model): loại AI tạo sinh làm việc với chữ.

## 2. Ba yếu tố làm AI tạo sinh bùng nổ

Tài liệu AI Fluency nêu ba "trụ cột". Thiếu một trụ thì AI tạo sinh chưa thể có như hôm nay.

| Yếu tố | Chuyện gì đã xảy ra |
|---|---|
| Thuật toán | Năm 2017, kiến trúc **transformer** ra đời. Nó xử lý được các đoạn văn dài tốt hơn hẳn các cách trước đó |
| Dữ liệu | Lượng dữ liệu số bùng nổ: trang web, kho mã nguồn, sách báo. Đó là nguyên liệu để huấn luyện |
| Sức mạnh tính toán | Các con chip như GPU đủ mạnh để huấn luyện mô hình trên toàn bộ lượng dữ liệu đó |

Ví dụ: bạn có công thức nấu ăn rất hay (thuật toán) nhưng không có nguyên liệu (dữ liệu) thì không nấu được. Có cả hai mà bếp quá nhỏ (tính toán) thì cũng không nấu nổi cho hàng nghìn người.

## 3. Nó làm được gì, hay sai ở đâu

Làm được (theo tài liệu AI Fluency): dùng ngôn ngữ linh hoạt, làm nhiều loại việc chung chung, học theo ví dụ bạn đưa, và kết nối với công cụ hoặc dữ liệu bên ngoài.

Hay sai: không biết gì sau một mốc thời gian nhất định, đôi khi nói sai với giọng rất tự tin, bị giới hạn lượng thông tin xử lý một lúc, và yếu ở suy luận phức tạp, toán. Bài 003 sẽ đi sâu vào các giới hạn này.

Cách nhớ nhanh: AI tạo sinh giống một người viết nhanh, đọc nhiều, nhưng không tự tra lại sách. Bạn dùng nó để có bản nháp tốt trong vài giây, rồi bạn là người đọc lại và quyết định.

Nhớ rằng mỗi giới hạn dẫn tới một thói quen cần có khi dùng: kiểm tra số liệu, kiểm tra tên riêng, và đưa đủ thông tin trong cùng cuộc trò chuyện.

## 4. Bảng thuật ngữ của bài

| Thuật ngữ | Nghĩa ngắn gọn | Nhớ bằng ví dụ |
|---|---|---|
| AI truyền thống | Phân tích hoặc phân loại dữ liệu có sẵn | Lọc thư rác |
| AI tạo sinh | Tạo nội dung mới | Viết một email chưa từng có |
| LLM | Mô hình ngôn ngữ lớn, AI tạo sinh làm việc với chữ | Chatbot trả lời bằng văn bản |
| Prompt | Phần bạn đưa vào cho AI: yêu cầu và tài liệu đi kèm | "Viết email xin nghỉ phép hai ngày" |
| Transformer | Thiết kế mô hình năm 2017, xử lý được đoạn văn dài | Nền của hầu hết LLM hiện nay |
| GPU | Loại chip tính toán rất mạnh, dùng để huấn luyện mô hình | "Bếp lớn" cho nhiều người ăn cùng lúc |

## 5. Một ngày dùng AI tạo sinh: ba tình huống

- Buổi sáng, bạn nhờ chatbot viết lại một email cho lịch sự hơn: tạo nội dung mới từ bản nháp của bạn.
- Buổi trưa, bạn dán một bài báo dài và nhờ tóm tắt: tạo ra bản tóm tắt chưa từng có trên mạng.
- Buổi tối, bạn hỏi một con số thống kê cụ thể: đây là chỗ dễ sai nhất, vì AI có thể nói rất tự tin mà vẫn sai.

Ba tình huống cho thấy cùng một công cụ vừa rất hữu ích, vừa cần bạn kiểm tra lại. Đó là lý do khóa này dạy cách dùng, không chỉ dạy nó là gì.

# Ví dụ

## Ví dụ mẫu (I Do): phân loại một việc

Việc: "Cho một bức ảnh, nói đây là ảnh mèo hay ảnh chó".

Cách nghĩ, từng bước:

1. Kết quả cuối cùng là gì? Một nhãn trong danh sách có sẵn (mèo, chó).
2. Có tạo ra thứ gì chưa từng tồn tại không? Không, chỉ chọn một nhãn.
3. Kết luận: **AI truyền thống** (phân loại).

Cùng việc đổi đi: "Vẽ một bức ảnh con mèo đội mũ" thì kết quả là ảnh mới chưa từng có: **AI tạo sinh**.

Vì sao lại phân loại theo kết quả mà không theo "độ thông minh"? Vì cả hai loại đều có thể rất giỏi. Điểm khác nhau chỉ là đầu ra: một lựa chọn trong danh sách có sẵn, hay một nội dung mới.

## Ví dụ mẫu thứ hai (I Do): một việc nằm giữa hai loại

Việc: "Cho một đoạn tin nhắn, nói tin nhắn đó vui hay buồn, rồi viết lại cho vui hơn".

Việc này gồm hai nửa, nên tách ra:

1. "Nói vui hay buồn": kết quả là một nhãn có sẵn, đây là phần phân loại (kiểu AI truyền thống).
2. "Viết lại cho vui hơn": kết quả là đoạn văn mới, đây là phần tạo sinh.

Bài học rút ra: một sản phẩm thật có thể trộn cả hai loại. Khi phân loại, hãy tách từng bước rồi xét đầu ra của mỗi bước.

## Cùng làm (We Do): điền vào chỗ trống

Việc: "Đọc một bài đánh giá khách sạn và cho biết khách khen hay chê".

1. Kết quả cuối cùng là ____ (một nhãn có sẵn hay nội dung mới?).
2. Vậy đây là việc của AI ____.

Gợi ý: so với ví dụ mẫu, khách "khen" hoặc "chê" có giống nhãn "mèo" hoặc "chó" không?

Đáp án: (1) một nhãn có sẵn (khen hoặc chê); (2) AI truyền thống.

## Tự làm (You Do): tự phân loại

Với mỗi việc, ghi "truyền thống" hoặc "tạo sinh" và một câu giải thích:

1. Viết một bài thơ về mùa thu theo yêu cầu của bạn.
2. Đoán một giao dịch thẻ ngân hàng có phải gian lận hay không.
3. Tóm tắt một báo cáo 20 trang thành 5 dòng.
4. Từ một đoạn mô tả, viết đoạn mã chương trình.

Đáp án có trong `quiz.md`.

# Lỗi hay gặp

Mỗi mục dưới đây là một hiểu lầm có thật của người mới, theo thứ tự: nghĩ sai, vì sao sai, nghĩ đúng.

1. **"AI tạo sinh chỉ là công cụ tìm kiếm."** Công cụ tìm kiếm tìm và trả về nội dung đã có sẵn. AI tạo sinh *tạo* câu trả lời mới từ những mẫu nó đã học, nên có thể viết ra thứ chưa ai viết, cũng có thể viết sai.
2. **"AI tạo sinh chỉ viết chữ."** Cùng ý tưởng tạo nội dung mới áp dụng cho ảnh, âm thanh, mã chương trình. LLM là một nhánh làm việc với chữ.
3. **"Có thuật toán tốt là đủ."** Transformer năm 2017 là một trụ. Không có dữ liệu khổng lồ và chip như GPU thì nó không đạt được kết quả như bây giờ.
4. **"AI tạo sinh hiểu như con người."** Nó học mẫu từ dữ liệu và tạo ra câu trả lời phù hợp mẫu đó. Điều này đủ để rất hữu ích, nhưng không đảm bảo câu trả lời đúng. Vì vậy bạn luôn cần kiểm chứng (bài 006).

5. **"Bản tóm tắt AI viết ra chắc chắn đúng vì nó dựa trên bài gốc."** AI tạo sinh có thể bỏ sót ý hoặc thêm một chi tiết không có trong bài gốc. Cách nghĩ đúng: so lại với bài gốc ở những chỗ quan trọng.

# Tóm tắt

- AI truyền thống phân tích hoặc phân loại dữ liệu có sẵn; AI tạo sinh tạo nội dung mới.
- LLM là AI tạo sinh làm việc với chữ.
- Ba trụ cột: thuật toán (transformer, 2017), dữ liệu và sức mạnh tính toán (GPU).
- AI tạo sinh linh hoạt nhưng có giới hạn: mốc kiến thức, nói sai có vẻ chắc chắn, giới hạn lượng thông tin, yếu ở toán và suy luận phức tạp.
- Bài tiếp theo: `002-how-llm-works` — LLM học và trả lời như thế nào.
