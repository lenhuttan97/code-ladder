# KeygraphHQ/shannon

- Link: https://github.com/KeygraphHQ/shannon
- Nhóm: security · Ngôn ngữ: TypeScript · License: AGPL-3.0
- Sao: 53,193 lúc 2026-12-13 · Release / commit mới nhất: v3.7.0 (2026-12-02)
- Đọc ngày: 2026-12-13

## Là gì
Shannon là pentester AI tự chủ cho ứng dụng web và API. Nó phân tích mã nguồn của bạn, xác định các đường tấn công, và thực thi khai thác thực tế để chứng minh lỗ hổng trước khi vào production. Nguyên lý: "No exploit, no report" — chỉ báo cáo khi có proof-of-concept có thể tái tạo, giảm tiếng ồn dự đoán từ máy quét. (Nguồn: README repo)

## Vấn đề nó giải quyết
Pentest thường chỉ xảy ra một lần một năm, trong khi đội phát triển ship mã liên tục, tạo khoảng trống bảo mật. Shannon đóng khoảng trống bằng cách cung cấp pentest tự động có thể chạy mọi bản build hoặc release.

## Cách hoạt động
Luồng: (1) Recon và phân tích lỗ hổng khám phá ứng dụng đang chạy, gán nó vào mã nguồn, chạy các agent chuyên biệt (Injection, XSS, SSRF, Authentication, Authorization); (2) agent phân tích mã nguồn bảo mật ánh xạ kiến trúc, ranh giới tin cậy, giao diện bị lộ, phụ thuộc, luồng dữ liệu, tài nguyên rủi ro cao; (3) finding reconciliation hợp nhất hai dòng ứng viên, loại trùng lặp, gom thành hàng chờ khai thác; (4) exploitation agents thử khai thác proof-of-concept thật đối với ứng dụng đang chạy; (5) validation loại bỏ mọi ứng viên Shannon không thể chứng minh; (6) reporting xuất PDF/Markdown/JSON/SARIF. Chạy trong container Docker tách biệt. Nguồn quan trọng: `docs/`, Docker worker image.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `npx @keygraph/shannon@latest setup` (cấu hình chứng thực tương tác)
- `npx @keygraph/shannon@latest start -u https://your-app.com -r /path/to/your/repo`
- Yêu cầu: Docker, Node 22+, chứng thực nhà cung cấp AI (Anthropic/OpenAI/xAI/Bedrock…)

Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là công cụ gọi API AI, cần Docker cho container worker; xử lý AI trên đám mây/provider, không cần GPU cục bộ).

## Ví dụ cụ thể
Input: `npx @keygraph/shannon@latest start -u https://staging.example.com -r ./repo`
Output: Shannon chạy pentest và xuất báo cáo PDF/Markdown/JSON/SARIF với các lỗ hổng đã chứng minh qua proof-of-concept. Ví dụ chi tiết xem README mục Quick Start.

## So sánh
| Shannon | Máy quét bảo mật truyền thống |
|---------|-------------------------------|
| Thực thi khai thác thật, chỉ báo cáo khi có proof-of-concept | Thường báo cáo suspected, không chứng minh |
| Dùng agent phân tích mã nguồn + khai thác | Thường chỉ quét biểu diện |
| Xuất SARIF 2.1.0, tích hợp CI/CD gate | Có tích hợp CI/CD nhưng ít chứng minh khai thác |

Dùng Shannon khi muốn pentest tự động chứng minh lỗ hổng trước release; dùng máy quét truyền thống khi cần quét nhanh quy mô lớn mà không cần khai thác thật.

## Hạn chế và rủi ro
- Chỉ chạy trên hệ thống bạn sở hữu hoặc có phép bằng văn bản từ chủ sở hữu; không chạy trên production.
- Findings vẫn cần review con người; báo cáo từ mô hình có thể chứa chi tiết yếu hoặc sai.
- Một lần chạy có thể mất 1-1.5 giờ và có thể tốn phí API mô hình.
- License AGPL-3.0, dùng được tự do với các ràng buộc copyleft.

## Dùng được cho code-ladder?
Có, với giới hạn. Track security/llm: hữu ích để hiểu cách pentester AI tự động tìm và chứng minh lỗ hổng; video phải góc "cách hoạt động" và phòng thủ (hiểu lỗ hổng để khắc phục), KHÔNG hướng dẫn tấn công bước chi tiết.

## Ý tưởng video
- Loại: tech · Level: L3 · Track: security · Độ dài ước tính: 8 phút
- Tiêu đề: "Shannon pentester AI tự chủ và nguyên lý 'no exploit, no report'"
- Dàn ý:
  - Môi: Pentest thủ công chỉ xảy ra năm một lần, nhiều ứng dụng nội bộ chưa được kiểm tra.
  - Hứa: Shannon phân tích mã nguồn và thực hiện khai thác thật để chỉ báo cáo lỗi có proof-of-concept.
  - Giải thích với sơ đồ động: recon + phân tích mã nguồn → reconciliation → exploitation agent → validation (loại bỏ ứng viên không chứng minh) → báo cáo PDF/SARIF.
  - Code-demo: `npx @keygraph/shannon@latest setup` rồi `start -u … -r …` (mô tả theo README, không chạy mã repo, không tấn công hệ thống thật).
  - So sánh: Shannon vs máy quét truyền thống (chứng minh khai thác vs báo cáo suspected).
  - Lỗi hay gặp: coi mọi finding là lỗi thực sự mà không review, chạy trên hệ thống không được phép.
  - Chốt: Shannon giúp tìm lỗ hổng trước khi vào production, nhưng phải dùng trên hệ thống được phép và review bằng con người.
- Sơ đồ động cần vẽ: Mã nguồn + ứng dụng chạy → recon & phân tích → hàng chờ khai thác → validation có proof-of-concept → báo cáo.

## Nguồn
- https://github.com/KeygraphHQ/shannon (README)
