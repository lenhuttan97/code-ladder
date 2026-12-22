---
title: "AI tạo sinh là gì"
track: llm/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://cloud.google.com/learn/what-is-artificial-intelligence  # định nghĩa AI, AI tạo sinh tạo nội dung mới từ mẫu đã học
  - https://developers.google.com/machine-learning/crash-course/classification/thresholding  # mô hình lọc thư rác trả xác suất, rồi so với ngưỡng
  - https://developers.google.com/machine-learning/crash-course/llm  # mô hình ngôn ngữ tính xác suất của token; chọn cao nhất hoặc bốc ngẫu nhiên
  - https://arxiv.org/abs/1706.03762  # bài báo năm 2017 giới thiệu kiến trúc transformer
  - https://github.com/microsoft/generative-ai-for-beginners  # giấy phép MIT; lịch sử từ học máy tới AI tạo sinh, vì sao không luôn chọn token cao nhất
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích AI là gì ở mức đơn giản: phần mềm học mẫu từ dữ liệu để đưa ra dự đoán hoặc quyết định.
- Giải thích vai trò của xác suất bên trong nhiều mô hình AI, và vì sao AI không phải lúc nào cũng lấy lựa chọn có xác suất cao nhất.
- Phân biệt AI truyền thống và AI tạo sinh, kèm một ví dụ cho mỗi loại.
- Kể ba yếu tố làm AI tạo sinh bùng nổ (kiến trúc transformer, dữ liệu, phần cứng) và nói mỗi yếu tố góp phần gì.

# Giải thích

Đây là bài đầu tiên của track `llm/core`, chưa cần học bài nào trước. Bậc L0 không cần biết lập trình. Bài này trả lời ba câu hỏi: AI là gì, bên trong nó tính toán ra sao, và vì sao AI tạo sinh hữu ích nhưng vẫn hay sai.

## 1. AI là gì?

**Trí tuệ nhân tạo** (AI, artificial intelligence) là tập hợp các kỹ thuật giúp máy làm những việc trước đây cần sự thông minh của con người: hiểu ngôn ngữ, nhận ra ảnh, gợi ý, phân loại, viết nội dung.

Nói AI "suy nghĩ như người" thì dễ hiểu nhầm. Cách gần với thực tế hơn: AI là phần mềm học các mẫu từ dữ liệu rồi dùng các mẫu đó để dự đoán hoặc quyết định.

Phần lớn AI ngày nay thuộc **học máy** (machine learning, ML). Người làm không viết tay từng luật. Họ cho **mô hình** xem nhiều ví dụ, chẳng hạn hàng nghìn email đã gắn nhãn "thư rác" hoặc "không phải thư rác". Mô hình là phần mềm được điều chỉnh trong quá trình **huấn luyện** (training) để nhận ra đặc điểm chung. Sau huấn luyện, nó dùng đặc điểm đó để chấm một email mới.

AI là một lĩnh vực rộng, có nhiều nhánh. Bài này tập trung vào các mô hình học máy đang dùng hằng ngày, đặc biệt là AI làm việc với chữ.

## 2. Bên trong AI: tính khả năng rồi chọn

Phần lớn mô hình AI hiện đại không trả lời ngay một đáp án chắc chắn. Chúng tính **xác suất** (probability) cho từng lựa chọn: một con số từ 0% đến 100% cho biết mô hình ước lượng lựa chọn đó phù hợp đến mức nào.

Ví dụ lọc thư rác. Với một email, mô hình có thể cho: thư rác 92%, không phải thư rác 8%. Ứng dụng dùng **ngưỡng** (threshold) để quyết định. Nếu ngưỡng là 50%, email này thành "thư rác". Nếu ngưỡng là 95%, nó được giữ lại trong hộp thư. Ngưỡng do người thiết kế chọn: ngưỡng thấp bắt được nhiều thư rác hơn nhưng dễ chặn nhầm thư thật hơn.

Với AI tạo sinh chữ, mỗi lần viết, mô hình tính xác suất cho các **token** kế tiếp, rồi chọn một token. Token là phần chữ nhỏ, có thể là cả từ hoặc một phần của từ; bài 002 giải thích kỹ hơn.

Giả sử đoạn đã có là "Hôm nay trời rất ___". Mô hình có thể cho bảng xác suất:

| Token tiếp theo | Xác suất |
|---|---:|
| đẹp | 45% |
| nóng | 25% |
| lạnh | 20% |
| mưa | 8% |
| bàn | 2% |

Có hai cách chọn thường gặp:

- **Lấy lựa chọn cao nhất** (greedy decoding): chọn token có xác suất lớn nhất. Với bảng trên, kết quả luôn là "đẹp". Cách này ổn định, dễ đoán.
- **Bốc theo xác suất** (sampling): mỗi token có cơ hội được chọn đúng bằng xác suất của nó: "đẹp" 45% số lần, "nóng" 25% số lần, và tiếp tục. Cách này làm câu trả lời đa dạng hơn, nhưng cùng một câu hỏi có thể ra hai kết quả khác nhau.

Vậy câu "AI tính xác suất rồi lấy giá trị cao nhất" đúng một nửa. Nhiều mô hình tính xác suất hoặc điểm số, nhưng cách chọn phụ thuộc mục đích: phân loại thường so với ngưỡng; viết chữ có thể lấy lựa chọn cao nhất hoặc bốc theo xác suất. Cũng có hệ thống AI dùng luật hoặc tìm kiếm, không dùng xác suất. Nhưng với phần lớn AI học máy bạn gặp hằng ngày, xác suất là ý tưởng trung tâm.

Xác suất ở đây là ước lượng của mô hình, không phải sự thật khách quan. Mô hình có thể nói 99% mà vẫn sai, vì dữ liệu học không đủ hoặc nó chưa từng gặp tình huống này. Đây là gốc của hallucination ở bài 003.

## 3. Hai kiểu AI: truyền thống và tạo sinh

**AI truyền thống** phân tích dữ liệu có sẵn rồi trả về một nhãn hoặc một con số trong danh sách cố định. Ví dụ: đọc email và trả "thư rác" hay "không phải thư rác"; nhìn ảnh và trả "mèo" hay "chó".

**AI tạo sinh** (generative AI) tạo ra nội dung mới: một email chưa từng có, một ảnh mới, một đoạn âm thanh, một đoạn mã. Điểm khác gốc nằm ở đầu ra: chọn trong danh sách có sẵn, hay tạo thứ chưa tồn tại. Tiêu chí phân biệt không phải độ thông minh, vì cả hai loại đều có thể rất giỏi.

**Mô hình ngôn ngữ lớn** (LLM, large language model) là nhánh AI tạo sinh làm việc với chữ. Khi viết câu trả lời, LLM lặp lại việc đoán token kế tiếp: chọn một token, thêm vào đoạn đã có, rồi đoán tiếp. Vì vậy nó viết được đoạn dài, và cũng vì vậy nó có thể trôi sang câu nghe hợp lý nhưng sai.

AI tạo sinh còn tạo ảnh và âm thanh. Các mô hình này cũng học phân bố và mẫu từ dữ liệu đã học để tạo đầu ra mới, dù đơn vị không phải token chữ.

## 4. Vì sao AI tạo sinh bùng nổ

Cho máy học từ văn bản không phải chuyện mới. Từ những năm 1990, người ta đã dùng thống kê để máy phân loại câu chữ. Sau đó mạng nơ-ron giúp máy xét được nghĩa của từ theo ngữ cảnh, nhưng vẫn đuối khi đoạn văn dài. Ba thứ sau gặp nhau thì AI tạo sinh mới có mặt ở khắp nơi:

| Yếu tố | Góp phần gì |
|---|---|
| Kiến trúc **transformer** (2017) | Nhận được đoạn văn dài hơn và tập trung vào phần liên quan nhất. Nó cũng chia việc tính toán ra chạy song song tốt hơn, nên huấn luyện nhanh hơn |
| Dữ liệu | Sách, bài viết, trang web ở dạng số. Mô hình học từ chính văn bản, không cần người gắn nhãn từng câu |
| Phần cứng | Chip như GPU xử lý được lượng dữ liệu và phép tính rất lớn trong thời gian chấp nhận được |

Hãy thử bỏ từng thứ. Không có dữ liệu thì kiến trúc tốt cũng không có gì để học. Không có phần cứng thì huấn luyện kéo dài tới mức không ai làm. Không có transformer thì mô hình khó dùng hết ngữ cảnh của đoạn văn dài.

## 5. Làm được nhiều, nhưng không tự kiểm tra

AI tạo sinh viết nháp, tóm tắt, dịch, giải thích và viết mã theo yêu cầu bằng lời nói thường ngày. Bạn không cần biết lập trình để dùng nó.

Điểm yếu nằm ngay ở cách nó hoạt động. Mô hình chọn chữ *phù hợp với mẫu đã học*. Trong các bước đó không có bước nào đối chiếu câu vừa viết với thực tế. Vì vậy một câu trôi chảy vẫn có thể sai. Hãy tập một thói quen ngay từ bài này: tên riêng, con số và ngày tháng thì tra lại trước khi dùng. Bài 003 nói kỹ từng giới hạn.

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một tình huống để phân tích.

## Ví dụ mẫu 1 (I Do): đọc xác suất của bộ lọc thư rác

Việc: một email mới được mô hình chấm "thư rác 88%, không phải thư rác 12%". Ứng dụng đặt ngưỡng 50%. Hỏi: ứng dụng làm gì, và đây là AI truyền thống hay tạo sinh?

Cách nghĩ, từng bước:

1. Mô hình đã tính xác suất cho hai lựa chọn.
2. So xác suất thư rác 88% với ngưỡng 50%: lớn hơn ngưỡng.
3. Kết quả: email bị đưa vào thư mục thư rác.
4. Đầu ra là một nhãn có sẵn, không phải nội dung mới. Đây là **AI truyền thống** (phân loại).

Đổi ngưỡng thành 95%: 88% nhỏ hơn 95%, email được giữ lại trong hộp thư. Cùng một mô hình, cùng một xác suất, quyết định khác vì ngưỡng khác. Điều này cho thấy "lấy giá trị cao nhất" và "quyết định cuối cùng" là hai bước khác nhau.

## Ví dụ mẫu 2 (I Do): chọn token kế tiếp

Đoạn đã có: "Hôm nay trời rất ___". Mô hình cho xác suất: đẹp 45%, nóng 25%, lạnh 20%, mưa 8%, bàn 2%.

Cách nghĩ, từng bước:

1. Nếu dùng greedy decoding (luôn lấy cao nhất), chọn "đẹp" (45%).
2. Nếu dùng sampling, "đẹp" được chọn khoảng 45% số lần, "nóng" 25%, "lạnh" 20%, "mưa" 8%, "bàn" 2%.
3. Cả hai đều là **AI tạo sinh**: đầu ra là token mới được ghép vào đoạn văn.
4. Xác suất 45% không có nghĩa "đẹp" chắc chắn đúng; đó chỉ là lựa chọn mô hình ước lượng phù hợp nhất.

## Cùng làm (We Do): điền vào chỗ trống

Việc: đọc một bài đánh giá khách sạn và cho biết khách khen hay chê.

1. Kết quả cuối cùng là một ____ có sẵn hay nội dung mới?
2. Nếu mô hình cho "khen" 70%, "chê" 30% và ngưỡng cho nhãn "khen" là 60%, kết quả là ____.
3. Đây là việc của AI ____.
4. Nếu sau đó khách nhờ viết lại lời khen cho hay hơn, phần việc đó là AI ____.

Gợi ý: so với bộ lọc thư rác, ở đây mô hình chọn giữa hai nhãn có sẵn. Ngưỡng 60% nghĩa là chỉ cần xác suất "khen" từ 60% trở lên.

Đáp án: (1) nhãn; (2) khen (70% từ 60% trở lên); (3) truyền thống; (4) tạo sinh.

## Tự làm (You Do): tự phân loại và đọc xác suất

Với mỗi câu, trả lời và giải thích một câu:

1. Viết một bài thơ về mùa thu theo yêu cầu của bạn: truyền thống hay tạo sinh?
2. Đoán một giao dịch thẻ ngân hàng có phải gian lận hay không: truyền thống hay tạo sinh?
3. Một mô hình viết tiếp câu và cho xác suất: "trời" 50%, "mưa" 30%, "nắng" 20%. Nếu luôn chọn lựa chọn cao nhất, token nào được chọn? Nếu bốc theo xác suất, "mưa" được chọn khoảng bao nhiêu phần trăm số lần?
4. Một bạn nói: "AI luôn chọn đáp án có xác suất cao nhất." Bạn sửa câu này thế nào cho đúng?

Đáp án: (1) tạo sinh, vì bài thơ là nội dung mới; (2) truyền thống, vì đầu ra là nhãn có sẵn; (3) "trời", và "mưa" khoảng 30% số lần; (4) "AI thường tính xác suất, rồi chọn theo ngưỡng, lấy cao nhất hoặc bốc theo xác suất tùy mục đích".

# Lỗi hay gặp

Mỗi mục dưới đây là một hiểu lầm có thật của người mới, theo thứ tự: nghĩ sai, vì sao sai, nghĩ đúng.

1. **"AI luôn chọn lựa chọn có xác suất cao nhất."** Luôn lấy cao nhất là greedy decoding, một cách chọn. Phân loại có thể dùng ngưỡng; nhiều mô hình tạo sinh dùng sampling để câu trả lời đa dạng. Nghĩ đúng: tính xác suất là bước chung; bước chọn tùy mục đích và cài đặt.
2. **"Xác suất cao nghĩa là đúng."** Xác suất là ước lượng của mô hình từ dữ liệu đã học, không phải sự thật. Mô hình có thể tự tin 99% mà vẫn sai, nhất là khi thiếu dữ liệu hoặc gặp việc lạ. Nghĩ đúng: dùng xác suất để tham khảo rồi kiểm chứng chi tiết quan trọng.
3. **"AI hiểu như con người."** AI học mẫu và quan hệ thống kê từ dữ liệu rồi tính xác suất hoặc điểm cho lựa chọn; nó không có ý thức và không tự kiểm chứng sự thật. Nghĩ đúng: AI hữu ích dù không "hiểu" theo cách của người, nên luôn cần kiểm chứng.
4. **"AI tạo sinh chỉ là công cụ tìm kiếm."** Công cụ tìm kiếm trả về nội dung đã có. AI tạo sinh tạo câu trả lời mới từ mẫu đã học, nên có thể viết ra thứ chưa ai viết và cũng có thể viết sai. Nghĩ đúng: kiểm tra nguồn gốc thông tin.
5. **"Chỉ cần thuật toán tốt là đủ."** Transformer năm 2017 chỉ là một trong ba yếu tố. Thiếu dữ liệu lớn và chip như GPU thì không huấn luyện được mô hình như bây giờ. Nghĩ đúng: xét cả ba yếu tố cùng nhau.

# Tóm tắt

- AI là phần mềm học mẫu từ dữ liệu để dự đoán hoặc quyết định; phần lớn AI ngày nay thuộc học máy.
- Nhiều mô hình AI tính xác suất cho các lựa chọn. Phân loại so với ngưỡng; LLM chọn token kế tiếp bằng cách lấy cao nhất (greedy) hoặc bốc theo xác suất (sampling).
- Xác suất là ước lượng, không phải sự thật; xác suất cao vẫn có thể sai.
- AI truyền thống trả nhãn hoặc con số có sẵn; AI tạo sinh tạo nội dung mới. LLM là AI tạo sinh làm việc với chữ.
- Ba yếu tố làm AI tạo sinh bùng nổ: kiến trúc transformer (2017), dữ liệu và phần cứng (GPU).
- Bài tiếp theo: `002-how-llm-works` — LLM học và trả lời như thế nào.
