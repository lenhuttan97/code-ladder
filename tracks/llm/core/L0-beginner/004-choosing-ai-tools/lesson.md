---
title: "Chọn công cụ AI"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/003-llm-limits
status: verified
scene3d: null
sources:
  - https://developers.openai.com/api/docs/guides/reasoning  # mô hình suy luận tạo token suy luận trước khi trả lời; hợp việc nhiều bước
  - https://developers.openai.com/api/docs/guides/reasoning-best-practices  # mô hình nhanh rẻ hơn, hợp việc rõ ràng; mô hình suy luận hợp việc phức tạp
  - https://platform.claude.com/docs/en/build-with-claude/context-windows  # nội dung đưa thêm vào chiếm cửa sổ ngữ cảnh
  - https://docs.ollama.com/  # chạy mô hình trên máy của mình, khác với mô hình đám mây
  - https://github.com/microsoft/generative-ai-for-beginners  # giấy phép MIT; so sánh các loại mô hình
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phân biệt mô hình trả lời nhanh và mô hình suy luận, rồi chọn loại hợp với việc.
- Nói tìm web, đọc file, bộ nhớ và agent bù cho giới hạn nào của LLM.
- Chọn nơi xử lý dữ liệu (đám mây hay máy mình) theo mức riêng tư.
- Đi qua bốn câu hỏi để chọn công cụ cho một việc cụ thể.

# Giải thích

Bài 003 chỉ ra bốn giới hạn của LLM. Các ứng dụng AI ngày nay gắn thêm nhiều nút bấm để bù cho chúng: "Tìm web", "Suy nghĩ", "Tải file lên". Bấm bừa thì có khi chờ lâu, có khi nhận tin cũ. Bài này giúp bạn biết nút nào dùng lúc nào.

Tên sản phẩm và tên nút đổi liên tục, nên bài không xếp hạng ứng dụng. Hãy học theo *khả năng*, rồi tìm khả năng đó trong ứng dụng bạn đang có.

## 1. Mô hình là động cơ, ứng dụng là chiếc xe

**Mô hình** là phần đoán token (bài 002). **Ứng dụng** là thứ bạn mở ra: ô chat, lịch sử, các nút. Một ứng dụng có thể cho chọn nhiều mô hình, và cùng một mô hình có thể nằm trong nhiều ứng dụng.

Phân biệt như vậy để biết đổi gì khi kết quả chưa tốt. Câu trả lời thiếu tin mới là do ứng dụng chưa bật tìm web, không phải do mô hình "ngu".

## 2. Trả lời nhanh hay suy luận

**Mô hình trả lời nhanh** viết câu trả lời ngay. **Mô hình suy luận** (reasoning model) viết ra một phần nháp trước: chia bài toán, thử vài hướng, rồi mới trả lời. Phần nháp đó cũng là token, nên bạn chờ lâu hơn và tốn nhiều hơn.

| | Trả lời nhanh | Suy luận |
|---|---|---|
| Hợp với | Việc rõ ràng, ít bước | Việc nhiều bước, nhiều điều kiện ràng buộc |
| Ví dụ | Dịch một đoạn, viết lại câu, đặt tên | Xếp thời khóa biểu cho 5 giáo viên, tìm lỗi trong một bài giải |
| Đổi lại | Dễ trượt ở bài nhiều bước | Chậm hơn, tốn hơn |

Trong ứng dụng, bạn thường gặp nó dưới tên như "Suy nghĩ" hoặc "Thinking". Một số ứng dụng tự chọn giúp bạn.

Suy luận lâu hơn không cho mô hình thêm *thông tin*. Hỏi giá vàng hôm nay thì mô hình suy luận vẫn không biết, nếu không có tìm web.

## 3. Bốn khả năng thêm vào

| Khả năng | Nó làm gì | Bù cho giới hạn nào | Vẫn phải để ý |
|---|---|---|---|
| **Tìm web** | Tìm trang rồi đưa nội dung cho mô hình đọc | Mốc kiến thức | Trang tìm được có thể sai; mở nguồn ra xem |
| **Đọc file** | Đưa nội dung file vào cuộc trò chuyện | Thiếu thông tin nên bịa | File dài chiếm cửa sổ ngữ cảnh |
| **Bộ nhớ** | Lưu ghi chú về bạn, đưa lại vào lần sau | Quên khi mở cuộc trò chuyện mới | Nó nhớ cả điều bạn không muốn; xem và xóa trong cài đặt |
| **Agent** | Tự làm nhiều bước bằng công cụ: mở trang, sửa file, gửi đi | Chỉ biết trả lời bằng chữ | Làm sai là sai thật, không chỉ sai trên giấy (bài 010) |

Bốn khả năng này không làm mô hình học thêm. Chúng đưa thêm chữ vào trước mặt nó, hoặc cho nó thêm tay chân.

Ngoài ra, nhiều ứng dụng cho AI **chạy code** để tính. Đó là cách bù cho điểm yếu về toán ở bài 003.

## 4. Dữ liệu đi đâu

Phần lớn chatbot chạy trên **đám mây**: chữ bạn gõ được gửi tới máy chủ của nhà cung cấp. Trước khi dùng cho việc riêng tư, tìm trong cài đặt hai điều: nội dung có được dùng để huấn luyện mô hình không, và được lưu bao lâu. Bản miễn phí, bản trả tiền và bản cho công ty có thể có quy định khác nhau.

Cũng có cách **chạy trên máy mình**: tải một mô hình mở về rồi dùng bằng phần mềm như Ollama. Dữ liệu không rời máy. Đổi lại máy phải đủ mạnh, và mô hình vừa với máy cá nhân thường yếu hơn mô hình lớn trên đám mây. Bài 019 hướng dẫn cách làm.

Bài 009 nói kỹ thông tin nào không được đưa vào AI.

## 5. Bốn câu hỏi để chọn

1. **Dữ liệu này có được gửi ra ngoài không?** Không: chạy trên máy mình, hoặc không dùng AI.
2. **Có cần thông tin mới không?** Có: bật tìm web.
3. **Câu trả lời có phải dựa vào tài liệu của tôi không?** Có: đưa file vào.
4. **Việc có nhiều bước ràng buộc nhau không?** Có: bật suy luận. Không: để chế độ nhanh.

Hỏi câu 1 trước, vì gửi đi rồi thì không lấy lại được. Ba câu sau chọn sai thì chỉ cần làm lại.

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một tình huống để phân tích.

## Ví dụ mẫu (I Do): chọn trường cho em

Việc: em tôi thi được 24 điểm. Tôi muốn danh sách ngành còn cơ hội, dựa trên điểm chuẩn năm nay.

1. **Gửi ra ngoài được không?** Điểm thi của em là chuyện riêng, nhưng tôi không cần ghi tên. "Một học sinh được 24 điểm" thì gửi được.
2. **Thông tin mới?** Có, "năm nay". Tôi bật tìm web. Không bật thì mô hình có thể lấy điểm chuẩn cũ mà không báo.
3. **Tài liệu của tôi?** Trường đã đăng file điểm chuẩn. Tôi tải về rồi đưa file vào, chắc hơn để AI tự tìm. Có file rồi thì tìm web chỉ còn để hỏi thêm học phí.
4. **Nhiều bước?** Phải lọc theo điểm, theo khối, theo học phí. Tôi bật suy luận.

Kết quả: đưa file, bật tìm web và suy luận, bỏ tên em. Trước khi điền nguyện vọng, tôi mở lại file gốc và so từng dòng điểm.

## Ví dụ mẫu thứ hai (I Do): đổi giọng một tin nhắn

Việc: viết lại "Mai nghỉ nha" cho lịch sự để gửi thầy.

Gửi được, không cần tin mới, không có tài liệu, chỉ một bước. Tôi dùng chế độ nhanh và không bật gì thêm. Bật suy luận ở đây chỉ làm tôi chờ lâu hơn.

## Cùng làm (We Do): tóm tắt biên bản họp công ty

Việc: có biên bản họp 12 trang, trong đó có lương của từng người. Bạn cần danh sách việc phải làm.

1. Dữ liệu có được gửi ra ngoài không? ____, vì ____.
2. Cần thông tin mới không? ____
3. Dựa vào tài liệu nào? ____
4. Nhiều bước ràng buộc nhau không? ____
5. Vậy bạn làm thế nào? ____

Gợi ý: phần nào của biên bản không cần cho việc này?

Đáp án: (1) Chưa được, vì có lương của người khác. (2) Không. (3) Chính biên bản đó. (4) Không, chỉ là tìm và liệt kê. (5) Dùng công cụ công ty cho phép; nếu chưa có thì hỏi trước. Bỏ phần lương ra khỏi file, đưa phần còn lại vào, để chế độ nhanh.

## Tự làm (You Do)

Với mỗi việc, đi qua bốn câu hỏi và ghi khả năng cần bật:

1. Hỏi thời tiết Đà Nẵng cuối tuần này.
2. Tìm chỗ mâu thuẫn trong bản nội quy câu lạc bộ 6 trang.
3. Nhờ phân tích nhật ký cá nhân của bạn trong ba năm.
4. Nghĩ 10 cái tên cho một con mèo.
5. Mở một ứng dụng AI bạn đang dùng, tìm xem bốn khả năng ở mục 3 nằm ở đâu và khả năng nào chưa có.

Đáp án câu 1–4 ở câu 6 của `quiz.md`. Câu 5 đạt khi bạn chỉ được từng nút hoặc nói được "ứng dụng này không có".

# Lỗi hay gặp

1. **"Cứ chọn mô hình mạnh nhất cho mọi việc."** Đổi giọng một tin nhắn mà chờ nửa phút thì không đáng. Nghĩ đúng: chọn loại vừa đủ, thấy chưa đạt mới nâng lên.
2. **"Mô hình suy luận thì không bịa."** Nó có nhiều bước nháp hơn, nhưng vẫn đoán token và vẫn thiếu những thông tin nó chưa có. Nghĩ đúng: suy luận giúp việc nhiều bước, còn sự thật thì kiểm chứng.
3. **"Đã bật tìm web nên câu trả lời là tin mới và đúng."** Nó có thể đọc trang cũ hoặc hiểu nhầm trang. Nghĩ đúng: mở nguồn, xem ngày đăng.
4. **"Nó nhớ tên tôi, vậy là nó đã học từ tôi."** Bộ nhớ là ghi chú được đưa lại vào cuộc trò chuyện, tham số không đổi (bài 002). Nghĩ đúng: vào cài đặt là xem và xóa được ghi chú đó.

# Tóm tắt

- Mô hình là phần đoán token; ứng dụng gắn thêm khả năng quanh nó.
- Nhanh cho việc rõ ràng; suy luận cho việc nhiều bước, đổi lại chậm và tốn hơn.
- Tìm web bù tin mới, đọc file bù thiếu thông tin, bộ nhớ giữ ghi chú, agent làm thay nhiều bước.
- Bốn câu hỏi: gửi đi được không, cần tin mới không, dựa vào tài liệu nào, có nhiều bước không.
- Bài tiếp theo: `005-ai-fluency-4d` — có công cụ rồi, dùng thế nào cho thành thạo.
