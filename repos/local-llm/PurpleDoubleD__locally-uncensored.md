# PurpleDoubleD/locally-uncensored

- Link: https://github.com/PurpleDoubleD/locally-uncensored
- Nhóm: local-llm · Ngôn ngữ: TypeScript · License: AGPL-3.0-only
- Sao: 8,401 lúc 2026-12-13 · Release / commit mới nhất: v3.1.6 (2026-12-08)
- Đọc ngày: 2026-12-13

## Là gì
Locally Uncensored là phòng studio AI cục bộ all-in-one cho desktop: chat, ảnh, video và agent code trong một ứng dụng. Miễn phí, mã opensource. Ở chế độ cục bộ mọi thứ chạy trên máy của bạn. Không Docker, không terminal, không file cấu hình. Có bản cho Windows, macOS (Apple Silicon), Linux, Android. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người dùng muốn dùng AI cục bộ nhưng bị đe dọa bởi rào cản kỹ thuật: Docker, terminal, file cấu hình, cần tài khoản. Locally Uncensored loại bỏ những rào cản này bằng ứng dụng desktop cài đặt xong dùng luôn.

## Cách hoạt động
Ứng dụng dùng Tauri v2 (backend Rust) + React 19/TypeScript/Tailwind CSS 4. Có model manager tìm và tải model phù hợp phần cứng, dùng ComfyUI để sinh ảnh/video. Có ba tab chính: Chat, Create (ảnh/video), Code (agent coding), Agent (công cụ web search, file, shell, MCP). Nguồn quan trọng: `src-tauri/`, `src/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải bản phát hành mới nhất (.exe/.msi/.dmg/.AppImage/.deb/.rpm/.apk) từ GitHub Releases
- Chạy installer như bình thường, lần đầu chạy wizard cài engine AI và ComfyUI nếu chưa có
- Chọn model qua model manager, rồi dùng tab Chat/Create/Code/Agent

Yêu cầu: Windows 10/11, macOS 14+ Apple Silicon, Linux, Android 7.0+. Có thể chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho chat (chạy trên CPU), nhưng sinh ảnh/video cần GPU.

## Ví dụ cụ thể
Sau khi cài, chọn một model qua model manager (ví dụ Llama 3.1 8B Abliterated 5 GB), sang tab Chat và nhắn tin. Model sẽ trả lời hoàn toàn cục bộ. Ví dụ chi tiết xem README mục Three steps và What is in the box.

## So sánh
| Locally Uncensored | LM Studio |
|--------------------|-----------|
| Có chat + ảnh + video + agent code + MCP trong một app | Chủ yếu chat và chạy model |
| Không cần Docker/terminal/config | Cũng cài dễ, nhưng ít tính năng hơn |
| Có agent code và công cụ web search | Không có agent code bản thân |

Dùng Locally Uncensored khi muốn một ứng dụng all-in-one AI cục bộ; dùng LM Studio khi chỉ cần quản lý và chạy model ngôn ngữ.

## Hạn chế và rủi ro
- Một số mô hình được quảng bá là "uncensored" (không kiểm duyệt) — nội dung nhạy cảm, chỉ mô tả trung tính, KHÔNG đưa ra hướng dẫn bypass hoặc dùng tấn công.
- License AGPL-3.0-only (copyleft), cần tuân thủ nếu phân phối lại.
- Sinh ảnh/video cần GPU đủ lớn (6-24 GB VRAM tùy model).

## Dùng được cho code-ladder?
Có. Track llm: dùng AI cục bộ trên desktop, có agent code; hữu ích cho pipeline video về AI cục bộ, nhưng video phải nhấn mạnh cách hoạt động và cài đặt, không nhấn mạnh tính "uncensored".

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Cài đặt và dùng AI hoàn toàn cục bộ với Locally Uncensored"
- Dàn ý:
  - Môi: Muốn dùng AI desktop nhưng sợ phải cài Docker, terminal, file cấu hình phức tạp.
  - Hứa: Locally Uncensored cài xong dùng luôn, không cần Docker hay terminal, toàn bộ chạy cục bộ.
  - Giải thích với sơ đồ động: model manager tải model → engine cục bộ xử lý → tab Chat/Create/Code/Agent dùng chung model.
  - Code/demo: cài app, chọn model, nhắn tin trong tab Chat (chưa chạy thử lệnh cài đặt thực tế).
  - So sánh: Locally Uncensored vs LM Studio (all-in-one vs chỉ chạy model).
  - Lỗi hay gặp: chọn model ảnh/video quá lớn không vừa VRAM của máy.
  - Chốt: Ứng dụng phù hợp người mới muốn AI cục bộ mọi thứ trong một cửa sổ.
- Sơ đồ động cần vẽ: Model manager → engine cục bộ → các tab Chat/Create/Code/Agent chia sẻ model.

## Nguồn
- https://github.com/PurpleDoubleD/locally-uncensored (README)
