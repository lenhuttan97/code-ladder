# BitterSecurity/Decepticon

- Link: https://github.com/BitterSecurity/Decepticon
- Nhóm: security · Ngôn ngữ: Python · License: Apache-2.0
- Sao: 11,504 lúc 2026-12-13 · Release / commit mới nhất: v2.2.2 (2026-10-28)
- Đọc ngày: 2026-12-13

## Là gì
Decepticon là agent Red Team tự chủ. Nó thực hiện các chuỗi tấn công thực tế — tinh trinh, khai thác, leo thác đặc quyền, di chuyển ngang, C2 — như một thợ tấn công thực sự sẽ làm, không giống như một máy quét. Mỗi chiến dịch Red bắt đầu với mục tiêu và quy tắc hành động (RoE) được operator phê duyệt. Có optional Plan mode thêm cuộc thảo luận và bảy kế hoạch đi kèm. (Nguồn: README repo)

## Vấn đề nó giải quyết
Không gian "AI + hacking" đầy các demo chỉ chạy nmap và viết báo cáo, chưa thực sự mô phỏng chuỗi tấn công của thợ tấn công thực sự. Decepticon muốn chạy các chuỗi tấn công thực tế, đối phó với sự phù hợp và thích nghi.

## Cách hoạt động
Kiến trúc hai mạng: mạng quản lý luôn bật (LiteLLM, PostgreSQL, Skillogy, LangGraph) và mạng sandbox luôn bật; các workload chuyên biệt (BloodHound CE, Sliver C2, REA/Ghidra) khởi động theo nhu cầu qua `ops_start(...)`. Orchestrator điều phối 16 specialist agent theo giai đoạn kill chain (tinh trinh, khai thác, post-exploitation, vulnerability research, domain specialists). Mọi lệnh chạy trong session tmux liên tục với phát hiện tự động prompt. Nguồn quan trọng: `docs/architecture.md`, `docs/agents.md`, `packages/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `curl -fsSL https://decepticon.red/install | bash` (macOS/Linux/WSL2)
- `decepticon onboard` (candid wizard: provider, API key, model profile)
- `decepticon` (khởi động core stack và vào terminal CLI)
Yêu cầu: Docker và Docker Compose v2. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (cần Docker).

## Ví dụ cụ thể
Sau `decepticon onboard`, chạy `decepticon`, rồi trong CLI dùng lệnh như `/plan`, `/mode red` để bắt đầu chiến dịch. Ví dụ chi tiết xem README mục Install và CLI Reference.

## So sánh
| Decepticon | PentestGPT |
|------------|------------|
| Thực hiện chuỗi tấn công thực tế, interactive shell liên tục | Chủ yếu hỗ trợ pentest thủ công qua prompt |
| 16 specialist agent theo kill chain, sandbox isolates | Ít tự động hóa hơn |

Dùng Decepticon khi muốn pentest tự động mô phỏng thợ tấn công thực sự trên hệ thống được phép; dùng PentestGPT khi cần hỗ trợ pentest thủ công.

## Hạn chế và rủi ro
- Chỉ dùng trên hệ thống/mạng có phép by explicitly từ chủ sở hữu; truy cập trái phép là phạm pháp.
- Có disclaimer pháp lý rõ ràng; người dùng chịu toàn bộ trách nhiệm.
- License Apache-2.0, dùng được tự do.

## Dùng được cho code-ladder?
Không trực tiếp. Track security: công cụ tấn công offensive, chỉ dùng để hiểu bảo mật tấn công trên hệ thống được phép; video không nên làm vì hướng về tấn công bước chi tiết.

## Ý tưởng video
- Không làm video: công cụ Red Team tự chủ thực hiện khai thác thực tế, nội dung nhạy cảm về tấn công bảo mật và không có góc phòng thủ/học tập rõ ràng trong README; theo quy tắc, đánh "không làm video".

## Nguồn
- https://github.com/BitterSecurity/Decepticon (README)
