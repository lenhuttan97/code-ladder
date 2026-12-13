# arjun988/blender-skills

- Link: https://github.com/arjun988/blender-skills
- Nhóm: media · Ngôn ngữ: TypeScript · License: MIT
- Sao: 7,376 lúc 2026-12-13 · Release / commit mới nhất: (chưa xác minh — không có release trên GitHub)
- Đọc ngày: 2026-12-13

## Là gì
Blender Skills là gói 95 kỹ năng chuyên biệt dành cho nghệ sĩ Blender, biến Cursor, Claude Code, Kiro và Codex thành nhóm kỹ thuật mỹ thuật cao cấp — không phải bot hướng dẫn. Mọi kỹ năng thực thi trực tiếp trong Blender qua MCP (không đi qua UI, không bước thủ công): Blender đang chạy ← BlenderMCP addon ← Cursor/Claude Code/Kiro/Codex. Các kỹ năng chia thành các nhóm: điều phối (blender-director), mô hình hóa, sản xuất, kỹ thuật, pipeline, phong cách cốt lõi, phong cách mở rộng, gói kinh dị, thế giới/bầu không khí, hướng dẫn thể loại và thời kì consoles. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người dùng Blender thường phải thao tác thủ công qua giao diện để tạo mô hình, vật liệu, ánh sáng, hoạt hình. Blender Skills cho phép agent code điều khiển Blender trực tiếp qua MCP, từ yêu cầu tự nhiên ("xây dựng một súng khoa học viễn tưởng sẵn sàng cho game") cho đến xuất thành asset.

## Cách hoạt động
Cài đặt 4 bước: (1) cài `uv`; (2) cài addon BlenderMCP (https://github.com/ahujasid/blender-mcp) trong Blender; (3) thanh bên Blender `N` → BlenderMCP → Kết nối đến Claude; (4) khởi động lại agent. Agent sau đó dùng kỹ năng `blender-director` để phân tích yêu cầu và định tuyến tự động qua các kỹ năng con (ví dụ: hard-surface → uv-workflow → materials → asset-optimization → export-pipeline). Nguồn quan trọng: `.claude/skills/`, `docs/BLENDER_MCP_SETUP.md`, `SKILLS_GUIDE.md`.

Luồng: yêu cầu tự nhiên → blender-director định tuyến → kỹ năng con thực thi trong Blender qua MCP → xuất asset.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `git clone https://github.com/arjun988/blender-skills.git` rồi `cp -r blender-skills/.claude/skills /path/to/your/project/.claude/skills/` (Claude Code)
- Tương tự cho Cursor/Kiro/Codex (sao chép thư mục kỹ năng vào đường dẫn kỹ năng của mỗi agent)
Yêu cầu: Blender chạy, BlenderMCP addon, `uv`, agent (Cursor/Claude Code/Kiro/Codex). Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (Blender có thể chạy trên CPU, nhưng render 3D sẽ chậm hơn).

## Ví dụ cụ thể
Input: "Xây dựng một súng khoa học viễn tưởng sẵn sàng cho Unreal Engine, 3k tam giác, PBR thực tế" → blender-director → hard-surface → uv-workflow → materials → asset-optimization → export-pipeline. Output: asset 3D đã xuất từ Blender. Ví dụ chi tiết xem README mục Usage Patterns và Workflow Pipelines.

## So sánh
| Blender Skills | ffmpeg-skill |
|----------------|--------------|
| Điều khiển Blender qua MCP để tạo asset 3D | Chỉnh sửa video qua FFmpeg |
| 95 kỹ năng mô hình hóa/điều phối/pipeline | 41 công cụ cắt/nối/phụ đề/âm thanh |
| Dành cho nội dung 3D/game | Dành cho video 2D |

Dùng Blender Skills khi muốn tạo asset 3D qua agent; dùng ffmpeg-skill khi muốn chỉnh sửa video.

## Hạn chế và rủi ro
- Render 3D trên CPU không GPU rời sẽ chậm.
- License MIT, dùng được tự do.
- Gói listing trên thị trường Anthropic đang được xem xét (cài trực tiếp từ GitHub trong khoảng này).

## Dùng được cho code-ladder?
Có. Track media: tạo asset 3D qua agent và Blender MCP; hữu ích cho pipeline video/game sinh từ AI.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: media · Độ dài ước tính: 7 phút
- Tiêu đề: "Tạo asset 3D trong Blender bằng agent qua Blender Skills"
- Dàn ý:
  - Môi: Tạo mô hình 3D trong Blender thường phải thao tác thủ công qua giao diện, tốn thời gian.
  - Hứa: Blender Skills cho agent điều khiển Blender trực tiếp qua MCP, từ yêu cầu tự nhiên đến xuất asset.
  - Giải thích với sơ đồ động: yêu cầu tự nhiên → blender-director định tuyến → kỹ năng con thực thi trong Blender qua MCP → xuất asset.
  - Code-demo: clone repo, sao chép thư mục `.claude/skills` vào dự án, kết nối BlenderMCP, rồi nhắn yêu cầu tạo asset (theo README, chưa chạy thử thực tế).
  - So sánh: Blender Skills vs ffmpeg-skill (tạo asset 3D vs chỉnh sửa video).
  - Lỗi hay gặp: bỏ qua cài BlenderMCP addon, render trên CPU chậm.
  - Chốt: Blender Skills phù hợp khi muốn tạo asset 3D/game qua agent.
- Sơ đồ động cần vẽ: Yêu cầu tự nhiên → blender-director → kỹ năng con → Blender qua MCP → asset xuất ra.

## Nguồn
- https://github.com/arjun988/blender-skills (README)
