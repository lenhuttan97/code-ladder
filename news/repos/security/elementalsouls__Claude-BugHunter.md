# elementalsouls/Claude-BugHunter

- Link: https://github.com/elementalsouls/Claude-BugHunter
- Nhóm: security · Ngôn ngữ: Python · License: MIT
- Sao: 38,042 lúc 2026-12-13 · Release / commit mới nhất: v2.1 (2026-06-05)
- Đọc ngày: 2026-12-13

## Là gì
claude-bughunter là gói kỹ năng drop-in cho hệ thống kỹ năng Claude Code. Cài một lần, Claude Code ngừng là chatbot và bắt đầu hành vi như nhà nghiên cứu lỗi bảo mật hoặc vận hành viên red team cao cấp: nó biết kỹ thuật, chuỗi mẫu, ánh xạ VRT, chuỗi CVE của nền tảng, và quy trình vệ sinh — và vẫn nằm trong phạm vi cho phép. Có 85 kỹ năng, 16 slash commands, 681 mẫu báo cáo lỗi đã công bố (633 mẫu được trích dẫn và kiểm toán riêng lẻ) qua 24 lớp lỗ hổng cốt lõi, ma trận tấn công danh tính/cơ sở hạ tầng doanh nghiệp, scaffolding thư mục chiến dịch, tích hợp Burp MCP. (Nguồn: README repo)

## Vấn đề nó giải quyết
Bug hunting thủ công cần nhớ nhiều kỹ thuật, mẫu báo cáo và quy trình; claude-bughunter đóng gói toàn bộ vào kỹ năng cho Claude Code, giúp agent tự động nạp kỹ năng phù hợp theo chủ đề thử nghiệm.

## Cách hoạt động
Tầng gồm: Think (bb-methodology + redteam-mindset: quy trình 5 giai đoạn phi tuyến, khung tư duy phê bình, kỷ luật vận hành viên red team), Hunt webapps (58 kỹ năng hunt-* tuyển từ 681 báo cáo HackerOne đã công bố: mẫu phát hiện theo từng lớp, payload, bảng bypass, chuỗi mẫu), Hit the perimeter (chuỗi nền tảng doanh nghiệp M365/Entra, Okta, vCenter, SSL-VPN, SharePoint, cloud IAM: chuỗi CVE 2024-2026 hiện nay + leo thác đặc quyền sau khi lấy credential), Ship it (triage-validation + báo cáo + evidence-hygiene: cổng 7 câu hỏi, mức severity nhận biết VRT, phản hồi ngoài phạm vi, redact PII, kết quả red team). Mọi kỹ năng kích hoạt tự động theo chủ đề — mô tả bạn đang thử nghiệm bằng tiếng Anh thông thường và kỹ năng liên quan nạp, không cần gọi theo tên. Nguồn quan trọng: `skills/`, `docs/`, `scripts/install.sh`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Trong Claude Code: `/plugin marketplace add elementalsouls/Claude-BugHunter` rồi `/plugin install claude-bughunter@elementalsouls`
- Hoặc `git clone https://github.com/elementalsouls/Claude-BugHunter.git && cd Claude-BugHunter && bash scripts/install.sh`
Yêu cầu: Claude Code (hoặc các harness khác đọc định dạng Agent Skills: OpenCode, Codex CLI, Hermes Agent, Google AntiGravity). Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là kỹ năng agent, không cần GPU).

## Ví dụ cụ thể
Mô tả: "Testing acme.com — một mục tiêu trong phạm vi HackerOne. Chạy recon và xếp hạng bề mặt." → kỹ năng nạp: web2-recon, offensive-osint, bb-methodology … liệt kê subdomain (subfinder + crt.sh) 47 host, live host (httpx) 12, v.v. Ví dụ chi tiết xem README mục Quickstart (là bản ghi hình minh họa).

## So sánh
| claude-bughunter | Tiện ích bảo mật độc lập |
|------------------|--------------------------|
| Gói kỹ năng cho agent (Claude Code), tự nạp theo chủ đề | Công cụ chạy độc lập, người thao tác chọn tính năng |
| 85 kỹ năng + 16 lệnh slash, 681 mẫu báo cáo | Thường chỉ có một vài tính năng quét |
| Tích hợp Burp MCP, scaffolding thư mục chiến dịch | Ít tích hợp vào agent hơn |

Dùng claude-bughunter khi muốn agent Claude Code hỗ trợ bug hunting theo quy trình có sẵn; dùng tiện ích độc lập khi cần công cụ chạy riêng lẻ.

## Hạn chế và rủi ro
- Hướng về red team/bug hunting, chỉ dùng trong phạm vi được phép (mục tiêu trong HackerOne hoặc hệ thống sở hữu/được phép).
- Bản ghi hình trong README là minh họa, không phải phiên thực.
- License MIT, dùng được tự do.

## Dùng được cho code-ladder?
Có, với giới hạn. Track security: hữu ích để hiểu các lớp lỗ hổng phổ biến và quy trình báo cáo để bảo vệ hệ thống; video phải góc "cách kỹ năng định tuyến theo chủ đề" và hiểu lỗ hổng để phòng thủ, KHÔNG hướng dẫn tấn công bước chi tiết.

## Ý tưởng video
- Loại: tech · Level: L3 · Track: security · Độ dài ước tính: 8 phút
- Tiêu đề: "Cách kỹ năng BugHunter định tuyến chủ đề thử nghiệm cho Claude Code"
- Dàn ý:
  - Môi: Bug hunting thủ công cần nhớ nhiều kỹ thuật và mẫu báo cáo, dễ bỏ sót.
  - Hứa: claude-bughunter đóng gói 85 kỹ năng và 16 lệnh slash vào Claude Code, kỹ năng tự nạp theo chủ đề thử nghiệm.
  - Giải thích với sơ đồ động: 4 tầng (Think → Hunt webapps → Hit the perimeter → Ship it) và kỹ năng nạp tự động theo chủ đề.
  - Code-demo: `/plugin install claude-bughunter@elementalsouls`, rồi mô tả mục tiêu thử nghiệm, xem kỹ năng liên quan nạp (theo README, không tấn công hệ thống thật).
  - So sánh: claude-bughunter vs tiện ích bảo mật độc lập (gói kỹ năng cho agent vs công cụ chạy riêng lẻ).
  - Lỗi hay gặp: thử nghiệm trên mục tiêu không có phép, coi mẫu báo cáo là lỗi chắc chắn.
  - Chốt: Dùng để hiểu các lớp lỗ hổng và quy trình báo cáo, nhằm bảo vệ hệ thống của riêng bạn.
- Sơ đồ động cần vẽ: Mô tả thử nghiệm (tiếng Anh) → nhận diện chủ đề → nạp kỹ năng phù hợp (thinking/hunting/perimeter/ship) → kết quả và báo cáo.

## Nguồn
- https://github.com/elementalsouls/Claude-BugHunter (README)
