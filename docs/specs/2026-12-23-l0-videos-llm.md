# Spec: video L0 llm/core

Date: 2026-12-23 · Status: approved (uỷ quyền) · Khung chung: `2026-12-23-l0-videos-design.md` · Plan: `docs/plans/2026-12-23-l0-videos-llm-plan.md`

## Người xem và mục tiêu

Người dùng chatbot hằng ngày, không biết lập trình. Sau 12 video họ hiểu vì sao AI
trả lời được, vì sao nó sai, và dùng nó an toàn, có kiểm chứng.

## Hình xuyên suốt

- Bong bóng chat: bạn màu xanh dương, AI màu xanh lá.
- Token là miếng ghép chữ. Xác suất là thanh ngang có phần trăm.
- Đỏ chỉ dành cho sai hoặc nguy hiểm, xanh lá `ok` cho đúng.

## Từng bài

| Bài | Video ngắn giải quyết | Cú lật | Khối của video dài | Hình đời thường |
|---|---|---|---|---|
| 001 AI tạo sinh | AI có luôn chọn đáp án khả năng cao nhất không? | xác suất cao vẫn có thể sai | AI học mẫu; xác suất và ngưỡng; truyền thống và tạo sinh; ba yếu tố bùng nổ; điểm yếu | người gác cổng lọc thư |
| 002 LLM chạy thế nào | AI viết từng chữ ra sao? | nó không soạn sẵn cả câu | token; vòng lặp bốn bước; temperature; ba giai đoạn học | bàn phím gợi ý từ; học phổ thông, học nghề, đi làm |
| 003 Giới hạn | Vì sao AI bịa mà giọng vẫn chắc? | hỏi lại không làm nó đúng hơn | mốc kiến thức; hallucination; cửa sổ ngữ cảnh; toán; bảng nhận diện | người ở đảo sáu tháng; bàn làm việc |
| 004 Chọn công cụ | Khi nào bật "Suy nghĩ", khi nào bật "Tìm web"? | suy luận lâu không thêm thông tin | động cơ và xe; nhanh hay suy luận; bốn khả năng; dữ liệu đi đâu; bốn câu hỏi | động cơ và chiếc xe |
| 005 4D | Vì sao cùng một AI, người này dùng hay người kia dùng dở? | giỏi viết prompt mới là một phần tư | bốn năng lực; ba cách làm việc; phiếu tự chấm; ca của Lan | bốn câu hỏi trước khi ký tên |
| 006 Chia việc | Việc nào giao AI, việc nào giữ? | khó hay dễ không phải tiêu chí | tách việc; hai câu hỏi; ba nhóm; việc phải tự làm; chuyến Đà Lạt | giao việc nhà trước chuyến đi |
| 007 Prompt | Vì sao AI trả lời chung chung? | thêm "bạn là chuyên gia" không cứu được | mục tiêu, bối cảnh, đầu ra; ví dụ mẫu; thẻ; sửa từng vòng | người giỏi vừa vào làm sáng nay |
| 008 Kiểm tra | Bài báo có thật, chi tiết vẫn sai | dừng ở câu "nguồn có thật không" là chưa đủ | đánh dấu; hai câu hỏi; ba kết quả; ca Transformer; ca tăng giảm 10% | cây bút gạch chân |
| 009 Trách nhiệm | Thông tin nào không được dán vào AI? | xoá tên chưa chắc đã đủ | đèn giao thông; nói rõ vai trò AI; thiên lệch; người đứng tên | đèn giao thông |
| 010 Agent | Agent khác chatbot chỗ nào? | nó báo "đã xong" chưa chắc đã xong | ai chọn bước; vòng nghĩ, làm, xem; ba rủi ro; bước cần duyệt | nhờ người tìm quán ăn |
| 011 MCP | MCP là gì, vì sao ai cũng nhắc? | chuẩn không có nghĩa là an toàn | 12 bộ nối còn 7; ba bên; một yêu cầu đi thế nào; bốn câu hỏi quyền | ổ cắm điện |
| 012 Bạn học AI | Vì sao học với AI thấy hiểu mà không nhớ? | cảm giác hiểu là của màn hình | cái bẫy; năm chặng; ca ngày và đêm; nhật ký học | đóng sách rồi kể lại |

## Bản quyền và kiếm tiền

- Bài **005** diễn giải khung AI Fluency (CC BY-NC-SA 4.0): video có dòng ghi công
  trên màn hình ở cảnh chốt, **không bật kiếm tiền**, ghi rõ trong `PLAN-<fmt>.md`.
- 11 bài còn lại đã được viết lại, không phụ thuộc nguồn NC.

## Lưu ý riêng

- Bài 002 mục 5 và ví dụ Python là phần tuỳ chọn, không đưa vào video `beginner`.
- Tên và nút sản phẩm đổi nhanh: chỉ nói khả năng ("Tìm web", "Suy nghĩ"), không
  xếp hạng ứng dụng. Câu về Gemini và Claude API ở bài 002 không đưa vào video.
- Số trong bảng xác suất là số minh hoạ: ghi "số minh hoạ" trên cảnh có thanh.
