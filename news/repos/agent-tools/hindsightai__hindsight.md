# hindsightai/hindsight

- Link: https://github.com/hindsightai/hindsight
- Nhóm: agent-tools · Ngôn ngữ: Python · License: MIT
- Sao: 72,426 lúc 2026-12-13 · Release / commit mới nhất: v1.3.2 (2026-12-10)
- Đọc ngày: 2026-12-13

## Là gì
Hindsight™ là hệ thống bộ nhớ agent được xây dựng để tạo agent thông minh hơn học hỏi theo thời gian. Hầu hết các hệ thống bộ nhớ agent tập trung vào ghi nhớ lịch sử cuộc trò chuyện. Hindsight tập trung vào tạo agent học hỏi, không chỉ ghi nhớ. Nó khắc phục các khuyết điểm của các kỹ thuật thay thế như RAG và đồ thị kiến thức, và đạt hiệu năng tiên tiến trên các tác vụ bộ nhớ dài hạn. (Nguồn: README repo)

## Vấn đề nó giải quyết
Các hệ thống bộ nhớ agent hiện tại chỉ ghi lại lịch sử cuộc trò chuyện (RAG, đồ thị kiến thức), không giúp agent thực sự học hỏi và cải thiện theo thời gian trên các tác vụ bộ nhớ dài hạn.

## Cách hoạt động
Hindsight hoạt động qua ba thao tác cốt lõi: retain (giữ lại), recall (gọi lại), reflect (suy ngẫm); cùng với các khái niệm: loại bộ nhớ, quan sát, mô hình tư duy & trang, mô hình quyết định, ngân hàng bộ nhớ. Khởi động server (Docker khuyên dùng), kết nối client (Python/Node/Go/CLI), rồi thêm Hindsight vào agent thông qua bọc LLM (2 dòng code), tích hợp, agent code hoặc server MCP. Hỗ trợ 25+ nhà cung cấp LLM qua biến môi trường, bao gồm cả local (ollama, lmstudio, llamacpp) và điểm cuối tương thích OpenAI. Nguồn quan trọng: `hindsight-docs/`, server API, clients.

Luồng: khởi động server → kết nối client → thêm vào agent qua bọc LLM/MCP → retain/recall/reflect qua các lần hội thoại.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Docker: `docker run -it --pull always --name hindsight --restart unless-stopped -p 8888:8888 -p 9999:9999 -e HINDSIGHT_API_LLM_API_KEY=$OPENAI_API_KEY -v hindsight-data:/home/hindsight/.pg0 images.hindsight.ai/hindsight:latest`
- Hoặc `pip install hindsight-api` rồi `hindsight-api`
- Kết nối client: `pip install hindsight-client -U` hoặc `npm install @vectorize-io/hindsight-client`
Yêu cầu: OPENAI_API_KEY (hoặc nhà cung cấp LLM khác), Docker khuyên dùng. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là server bộ nhớ agent, xử lý LLM qua API đám mây hoặc local, không cần GPU cục bộ).

## Ví dụ cụ thể
Input: Khởi động server Docker, rồi client gọi API để retain/recall/reflect qua cuộc trò chuyện agent. Output: kết quả bộ nhớ dài hạn có độ chính xác cao trên LongMemEval. Ví dụ chi tiết xem README mục Quick Start và Adding Hindsight to Your Agent.

## So sánh
| Hindsight | RAG thông thường |
|-----------|------------------|
| Agent học hỏi, không chỉ ghi nhớ | Chủ yếu truy xuất đoạn văn bản cũ |
| Có ba thao tác retain/recall/reflect | Chủ yếu truy xuất và sinh câu trả lời |
| Hiệu năng tiên tiến trên LongMemEval | Tùy chất liệu và độ trùng |

Dùng Hindsight khi muốn agent học hỏi và cải thiện bộ nhớ dài hạn; dùng RAG thông thường khi chỉ cần truy xuất tài liệu cũ.

## Hạn chế và rủi ro
- Dữ liệu bộ nhớ cần được bảo mật (chứa lịch sử cuộc trò chuyện).
- License MIT, dùng được tự do.
- Cần khóa API LLM (hoặc dùng local model) để vận hành.

## Dùng được cho code-ladder?
Có. Track agent-tools: thêm khả năng nhớ và học dài hạn cho agent; hữu ích cho pipeline video về agent và bộ nhớ AI.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: none · Độ dài ước tính: 8 phút
- Tiêu đề: "Hindsight: hệ thống bộ nhớ agent học hỏi, không chỉ ghi nhớ"
- Dàn ý:
  - Môi: Hệ thống bộ nhớ agent hiện tại chỉ ghi lịch sử cuộc trò chuyện, không giúp agent học hỏi theo thời gian.
  - Hứa: Hindsight tạo agent học hỏi, không chỉ ghi nhớ, qua ba thao tác retain/recall/reflect và đạt hiệu năng tiên tiến trên LongMemEval.
  - Giải thích với sơ đồ động: khởi động server → kết nối client → thêm vào agent qua bọc LLM/MCP → retain/recall/reflect qua các lần hội thoại.
  - Code-demo: `docker run ... images.hindsight.ai/hindsight:latest`, rồi kết nối client và gọi retain/recall (theo README, chưa chạy thử thực tế).
  - So sánh: Hindsight vs RAG thông thường (học hỏi dài hạn vs truy xuất đoạn văn bản).
  - Lỗi hay gặp: bỏ qua bảo mật dữ liệu bộ nhớ, thiếu khóa API LLM.
  - Chốt: Hindsight phù hợp khi muốn agent cải thiện bộ nhớ dài hạn và học hỏi từ kinh nghiệm.
- Sơ đồ động cần vẽ: Nhiều lần hội thoại → retain/recall/reflect → bộ nhớ dài hạn → agent thông minh hơn.

## Nguồn
- https://github.com/hindsightai/hindsight (README)
