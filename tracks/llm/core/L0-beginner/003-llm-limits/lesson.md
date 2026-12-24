---
title: "Vì sao AI bịa: giới hạn của LLM"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/002-how-llm-works
status: recorded
scene3d: null
sources:
  - https://arxiv.org/abs/2311.05232  # khảo sát về hallucination: định nghĩa, hai loại, lỗi lan dần như quả cầu tuyết, mô hình có xu hướng chiều ý người hỏi
  - https://arxiv.org/abs/2307.03172  # 2023: thông tin ở giữa ngữ cảnh dài bị dùng kém hơn đầu và cuối
  - https://arxiv.org/abs/2201.11903  # 2022: trình bày từng bước cải thiện một số bài toán và suy luận
  - https://platform.claude.com/docs/en/build-with-claude/context-windows  # context window gồm cả câu trả lời; nhiều hơn không tự động tốt hơn
  - https://platform.claude.com/docs/en/about-claude/models/overview  # ví dụ nhà cung cấp công bố mốc kiến thức của từng mô hình
  - https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations  # cho phép AI nói không biết
  - https://aistudio.google.com/docs/prompting-strategies  # bật tìm web cho tin mới, bật chạy code cho phép tính
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kể bốn giới hạn của LLM: mốc kiến thức, hallucination, cửa sổ ngữ cảnh, toán và suy luận nhiều bước.
- Giải thích vì sao mô hình bịa mà giọng vẫn chắc chắn, dựa trên vòng lặp đoán token.
- Nhìn một tình huống và chỉ ra giới hạn nào đang gây lỗi.
- Chọn một cách giảm rủi ro phù hợp với từng giới hạn.

# Giải thích

Bài 002 cho thấy LLM viết bằng cách đoán token kế tiếp, và tham số của nó không đổi khi trò chuyện. Bốn giới hạn dưới đây đều suy ra từ hai điều đó. Biết chúng, bạn sẽ biết lúc nào phải tra lại, thay vì tin hết hoặc bỏ hẳn công cụ.

## 1. Mốc kiến thức: nó không biết chuyện mới

Dữ liệu huấn luyện phải dừng ở một ngày nào đó. Ngày đó gọi là **mốc kiến thức** (knowledge cutoff). Chuyện xảy ra sau mốc không có trong tham số của mô hình.

Giống như một người vừa trở về sau sáu tháng ở trên đảo không có mạng. Họ vẫn giỏi những gì đã biết, nhưng hỏi giá xăng hôm nay thì họ chỉ đoán theo giá cũ.

Mỗi mô hình có mốc riêng, và nhà cung cấp thường công bố trong trang giới thiệu mô hình.

**Cách giảm rủi ro:** với giá cả, tin tức, quy định mới, hãy bật chức năng tìm web, dán thông tin thật vào, hoặc tra thẳng nguồn chính thức.

## 2. Hallucination: bịa mà nghe rất thật

**Hallucination** là khi mô hình viết ra nội dung nghe hợp lý nhưng sai. Có hai kiểu:

- **Sai so với thực tế:** nêu một cuốn sách không tồn tại, gán nhầm năm cho một sự kiện.
- **Sai so với thứ bạn đưa:** bạn dán một bài báo nhờ tóm tắt, bản tóm tắt lại có chi tiết không nằm trong bài.

Hãy nhớ lại vòng lặp ở bài 002. Mô hình chọn token *hợp với đoạn đang viết*, và không có bước nào hỏi "điều này có thật không?". Khi thiếu thông tin, nó vẫn có một bảng xác suất và vẫn chọn được một token. Tên tác giả, tên tạp chí, số trang đều có khuôn quen thuộc, nên nó ghép ra một trích dẫn trông y như thật.

Một lỗi nhỏ còn kéo theo lỗi khác. Token sai vừa viết ra trở thành đầu vào cho lần đoán sau, nên các câu tiếp theo được xây trên chỗ sai đó. Các nhà nghiên cứu so sánh hiện tượng này với quả cầu tuyết lăn xuống dốc, càng lăn càng to.

**Cách giảm rủi ro:** nói rõ rằng AI được phép trả lời "tôi không đủ thông tin"; đưa tài liệu thật cho nó dựa vào; tự tra lại tên riêng, con số, trích dẫn. Các cách này giảm lỗi chứ không xóa hết. Bài 008 dạy cách kiểm tra từng bước.

## 3. Cửa sổ ngữ cảnh: bàn làm việc có hạn

**Cửa sổ ngữ cảnh** (context window) là toàn bộ chữ mô hình xét được trong một lần trả lời: lịch sử trò chuyện, tài liệu bạn dán vào, và cả câu trả lời nó đang viết.

Có thể hiểu là một chiếc bàn làm việc. Bàn có kích thước cố định, giấy tờ nhiều quá thì phải bỏ bớt. Và ngay cả khi mọi thứ còn nằm trên bàn, bàn bừa vẫn khó tìm.

Vì vậy dán nhiều hơn không tự động tốt hơn. Khi ngữ cảnh dài ra, độ chính xác có thể giảm. Một nghiên cứu năm 2023 còn thấy các mô hình được thử dùng thông tin ở đầu và cuối tốt hơn thông tin nằm ở giữa.

**Cách giảm rủi ro:** chỉ đưa phần liên quan, hỏi từng phần của tài liệu dài, nhắc lại yêu cầu quan trọng ở cuối, và mở cuộc trò chuyện mới khi đổi chủ đề.

## 4. Toán và suy luận nhiều bước

Khi tính nhẩm bằng chữ, LLM vẫn đang đoán token. Một phép tính dài có nhiều bước, sai một bước là các bước sau sai theo, còn giọng văn thì không đổi.

Yêu cầu trình bày từng bước giúp ích ở một số bài toán, và bạn cũng dễ dò lỗi hơn. Các mô hình mới giỏi hơn trước ở phần này, và nhiều ứng dụng cho AI chạy code để tính. Dù vậy, lời giải trình bày đẹp không phải bằng chứng là đúng.

**Cách giảm rủi ro:** bật chức năng chạy code nếu có, hoặc nhờ AI nêu công thức rồi tự bấm máy tính hay dùng bảng tính.

## 5. Bảng nhận diện nhanh

| Dấu hiệu trong việc của bạn | Giới hạn cần nghĩ tới | Làm gì |
|---|---|---|
| "Hôm nay", "mới nhất", giá, luật mới | Mốc kiến thức | Tìm web, dán thông tin thật |
| Tên riêng, số liệu, trích dẫn, đường dẫn | Hallucination | Tra từng chi tiết ở nguồn ngoài |
| Tài liệu dài, trò chuyện đã lâu | Cửa sổ ngữ cảnh | Chia nhỏ, nhắc lại yêu cầu |
| Nhiều phép tính nối nhau | Toán và suy luận | Tính lại bằng công cụ |

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một tình huống để phân tích.

## Ví dụ mẫu (I Do): giá vàng hôm nay

Bạn hỏi "Hôm nay giá vàng bao nhiêu?". Chatbot không tìm web và trả lời một con số cụ thể.

1. Tôi tìm dấu hiệu trước. Có chữ "hôm nay", nên nghĩ tới **mốc kiến thức**: con số này không thể có trong dữ liệu huấn luyện.
2. Vậy con số ở đâu ra? Mô hình vẫn phải chọn một token, nên nó ghép một con số hợp khuôn. Đó là **hallucination**, hệ quả của việc thiếu thông tin.
3. Tôi có hỏi lại cho chắc không? Không. Hỏi lại chỉ chạy lại vòng lặp đó, vẫn thiếu dữ liệu như cũ.
4. Tôi mở trang niêm yết giá của nơi bán. Nếu cần AI phân tích, tôi dán bảng giá thật vào.

## Ví dụ mẫu thứ hai (I Do): cộng doanh thu 40 dòng

Bạn dán 40 dòng số liệu và nhờ tính tổng.

1. Dữ liệu do tôi đưa, nên mốc kiến thức không liên quan.
2. 40 dòng khá ngắn, cửa sổ ngữ cảnh chưa phải vấn đề chính.
3. Cộng 40 số là nhiều bước nối nhau, nên giới hạn ở đây là **toán**.
4. Tôi dùng hàm `SUM` trong bảng tính. AI có thể giúp tôi viết công thức, còn con số cuối do bảng tính đưa ra.

Cách làm chung: đi qua từng giới hạn, loại cái không liên quan, rồi mới chọn cách xử lý.

## Cùng làm (We Do): hợp đồng 200 trang

Bạn dán hợp đồng 200 trang rồi hỏi về một điều khoản ở giữa. Chatbot trả lời nhầm sang điều khoản khác.

1. Dấu hiệu là tài liệu rất ____, nên giới hạn cần nghĩ tới là ____.
2. Điều khoản nằm ở ____ tài liệu, đúng chỗ dễ bị dùng kém nhất.
3. Cách xử lý: ____.

Gợi ý: nhớ chiếc bàn làm việc ở mục 3.

Đáp án: (1) dài; cửa sổ ngữ cảnh. (2) giữa. (3) Chỉ dán chương có điều khoản đó, đặt câu hỏi ở cuối, và yêu cầu trích nguyên văn điều khoản để bạn đối chiếu.

## Tự làm (You Do)

Với mỗi tình huống, ghi giới hạn chính và một cách xử lý. Đáp án ở câu 7 của `quiz.md`.

1. Chatbot đưa đường dẫn tới một bài báo, bấm vào thì trang không tồn tại.
2. Nhờ tính lãi kép 5 năm có gửi thêm hằng tháng, kết quả lệch với máy tính.
3. Hỏi về quy định ban hành tháng trước, chatbot trả lời theo quy định cũ.
4. Sau hai tiếng trò chuyện, chatbot quên yêu cầu "viết cho trẻ em" bạn nêu ở đầu.

# Lỗi hay gặp

1. **"Nó trả lời chắc chắn nên chắc đúng."** Giọng văn trôi chảy là sản phẩm của việc đoán token, dù nội dung đúng hay sai. Nghĩ đúng: xét chi tiết, đừng xét giọng.
2. **"Hỏi lại lần nữa là nó tự sửa."** Lần hai có thể khác lần đầu, nhưng khác không có nghĩa là đúng hơn. Nếu bạn nói "sai rồi", nó còn có thể đổi cả câu đang đúng. Nghĩ đúng: đưa thêm thông tin thật, hoặc tra nguồn ngoài.
3. **"AI cố tình nói dối."** Mô hình không biết câu đó sai để mà giấu. Nó chỉ viết tiếp theo khuôn quen thuộc. Nghĩ đúng: chỗ nào thiếu thông tin thì chỗ đó dễ bịa, nên hãy đưa thông tin vào.
4. **"Dán hết tài liệu vào cho chắc."** Phần thừa làm loãng phần cần. Nghĩ đúng: chọn phần liên quan trước khi dán.

# Tóm tắt

- Mốc kiến thức: chuyện sau ngày dừng dữ liệu thì phải tìm web hoặc tự đưa vào.
- Hallucination: mô hình luôn chọn được một token, kể cả khi thiếu thông tin, nên bịa mà vẫn trôi chảy.
- Cửa sổ ngữ cảnh có hạn; dán nhiều hơn không tự động tốt hơn.
- Phép tính nhiều bước thì tính lại bằng công cụ.
- Giọng tự tin và việc hỏi lại đều không phải bằng chứng.
- Bài tiếp theo: `004-choosing-ai-tools` — chọn công cụ AI hợp với việc.
