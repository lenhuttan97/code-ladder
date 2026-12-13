# Niko1221/Strata

- Link: https://github.com/Niko1221/Strata
- Nhóm: local-llm · Ngôn ngữ: C++ · License: MIT
- Sao: 62,229 lúc 2026-12-13 · Release / commit mới nhất: v0.2.30 (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì
Strata là ứng dụng chạy AI mạnh mẽ trên máy của riêng bạn: chat, viết code và làm việc với ảnh, hoàn toàn cục bộ. Miễn phí, mã opensource, không cần tài khoản. Có bản desktop app (Windows/Linux/Mac) và bản terminal (`strata launch`). Kết nối với Claude Code, Codex CLI, OpenCode, Hermes Agent và hơn nữa qua API tương thích OpenAI/Anthropic. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người dùng muốn dùng AI nhưng lo lắng về quyền riêng dữ liệu khi gửi lên cloud, hoặc không muốn tạo tài khoản và trả phí 매달. Strata cho phép chạy model LLM hoàn toàn trên máy cá nhân.

## Cách hoạt động
Desktop app dùng Tauri với engine cục bộ; người dùng chọn model (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Hy4-Flash, Inkling 2 Mini, v.v.) và tải pack từ Hugging Face. App sau đó cung cấp API tương thích OpenAI/Anthropic để các agent (Claude Code, Codex, OpenCode, Hermes…) kết nối. Các file nguồn quan trọng: `app/`, `docs/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải bản phát hành mới nhất (.exe/.dmg/.AppImage) từ GitHub Releases
- Hoặc terminal: `curl -fsSL .../install.sh -o install.sh && sh install.sh`, rồi `strata launch`
- Chọn model và bắt đầu chat, hoặc `strata connect` để xem hướng dẫn kết nối agent

Yêu cầu: NVIDIA RTX 20/30/40/50, AMD Radeon, Intel Arc, Apple Silicon M1+; macOS/Linux/Windows. Có thể chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có qua CPU nhưng chậm, chỉ khuyên model nhỏ.

## Ví dụ cụ thể
Sau `strata launch`, chọn một model (ví dụ Qwen4-35B-A3B pack Strata Compact 11.49 GB), rồi chat trong cửa sổ app. Để kết nối agent, chạy `strata connect` và làm theo hướng dẫn cho Claude Code/OpenCode/…

## So sánh
| Strata | Ollama |
|--------|--------|
| Có desktop app tích hợp chat + terminal | Chủ yếu dòng lệnh và server |
| Kết nối agent qua API OpenAI/Anthropic | Cũng có API |
| Model pack theo dung lượng VRAM (Compact/Balanced/Ultra) | Chọn model theo tên Hugging Face |

Dùng Strata khi muốn giao diện desktop toàn diện và kết nối agent; dùng Ollama khi chỉ cần chạy model nhanh qua dòng lệnh.

## Hạn chế và rủi ro
- Model lớn cần VRAM/RAM nhiều; trên máy yếu sẽ chạy rất chậm hoặc không chạy được.
- License MIT, dùng được tự do.
- Một số pack chỉ khuyên dùng với card màn hình đủ lớn.

## Dùng được cho code-ladder?
Có. Track llm: chạy AI cục bộ trên desktop và kết nối agent; hữu ích cho pipeline video về AI cục bộ.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Chạy AI cục bộ trên máy mình với Strata"
- Dàn ý:
  - Môi: Bạn muốn dùng AI nhưng không muốn gửi dữ liệu lên cloud hoặc tạo tài khoản.
  - Hứa: Strata cho phép chạy model LLM hoàn toàn trên máy, không cần tài khoản.
  - Giải thích với sơ đồ động: model pack từ Hugging Face → engine cục bộ → API OpenAI/Anthropic → agent kết nối.
  - Code/demo: cài Strata, `strata launch`, chọn model, chat.
  - So sánh: Strata vs Ollama (desktop app tích hợp vs dòng lệnh).
  - Lỗi hay gặp: chọn model quá lớn không vừa VRAM/RAM của máy.
  - Chốt: Strata phù hợp với người mới muốn AI cục bộ có giao diện đẹp.
- Sơ đồ động cần vẽ: Model pack → engine cục bộ → API → agent (Claude Code/OpenCode/…).

## Nguồn
- https://github.com/Niko1221/Strata (README)
