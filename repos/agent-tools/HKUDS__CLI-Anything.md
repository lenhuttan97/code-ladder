# HKUDS/CLI-Anything

- Link: https://github.com/HKUDS/CLI-Anything
- Nhóm: agent-tools · Ngôn ngữ: Python · License: Apache-2.0
- Sao: 73,135 lúc 2026-12-13 · Release / commit mới nhất: v0.4.0 (2026-06-25)
- Đọc ngày: 2026-12-13

## Là gì
CLI-Anything: "Làm TẤT CẢ phần mềm trở nên agent-native." Giải pháp một dòng lệnh để làm mọi phần mềm sẵn sàng cho agent (Pi, OpenClaw, nanobot, Cursor, Claude Code, v.v.). Có CLI-Hub (`pip install cli-anything-hub` rồi `cli-hub install <name>`) để duyệt, cài và quản lý mọi CLI do cộng đồng xây dựng. Mỗi CLI tạo ra đi kèm định nghĩa kỹ năng `SKILL.md` có thể tìm thấy bằng AI. Có báo cáo kỹ thuật trên arXiv (arXiv:2606.03854), hơn 2.461 kiểm thử pass, và 18 bản demo thực tế. (Nguồn: README repo)

## Vấn đề nó giải quyết
Hôm nay phần mềm phục vụ con người qua giao diện đồ họa; ngày mai người dùng sẽ là agent. CLI-Anything kết nối khoảng cách giữa agent AI và phần mềm trên thế giới bằng cách bọc phần mềm đó thành CLI có thể gọi bằng agent.

## Cách hoạt động
CLI-Anything tạo các harness CLI cho phần mềm/dịch vụ (GIS, chỉnh sửa video, mô phỏng phân tử, trò chơi, cloud, v.v.: ArcGIS Pro, QGIS, Blender, Kdenlive, Obsidian, Calibre, UEAtelier…). Mỗi harness là một CLI Python có lệnh con, xuất JSON + kết quả dành cho con người, và đi kèm `SKILL.md` để agent tìm thấy. CLI-Hub là đăng ký trung tâm để duyệt/tìm kiếm/cài đặt mọi CLI bằng một lệnh `pip`. Nguồn quan trọng: `skills/`, `public_registry.json`, `guides/`, `CLI-Hub`.

Luồng: phần mềm mục tiêu → harness CLI-Anything → lệnh CLI xuất JSON → agent gọi qua MCP/SKILL.md.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `pip install cli-anything-hub` rồi `cli-hub install <name>`
- Hoặc cài từng harness CLI từ registry
Yêu cầu: Python >= 3.10, Click >= 8.0. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là CLI Python, không cần GPU).

## Ví dụ cụ thể
Input: `cli-hub install qgis` rồi gọi các lệnh CLI của QGIS qua agent. Output: kết quả JSON từ harness QGIS (tạo bản đồ, phân tích GIS…). Ví dụ chi tiết xem README mục News và Quick Start.

## So sánh
| CLI-Anything | Tự viết wrapper CLI |
|--------------|---------------------|
| Đăng ký trung tâm CLI-Hub, 18+ harness sẵn có | Người phát triển tự viết mỗi wrapper |
| Mỗi CLI đi kèm SKILL.md cho agent | Thường không có định nghĩa kỹ năng |
| Xuất JSON + dành cho con người | Tuỳ từng wrapper |

Dùng CLI-Anything khi muốn làm nhiều phần mềm trở nên agent-native nhanh qua đăng ký tập trung; tự viết wrapper khi chỉ cần một phần mềm duy nhất và kiểm soát hoàn chỉnh.

## Hạn chế và rủi ro
- Độ hỗ trợ phụ thuộc vào từng harness trong registry; không phải mọi phần mềm đều có.
- License Apache-2.0, dùng được tự do.
- Một số harness làm việc với phần mềm thương mại (ArcGIS, Unreal…) cần giấy phép riêng của phần mềm đó.

## Dùng được cho code-ladder?
Có. Track agent-tools: làm phần mềm hiện có trở nên agent-native qua CLI; hữu ích cho pipeline video về agent và tự động hóa phần mềm.

## Ý tưởng video
- Loại: tech · Level: L2 · Track: none · Độ dài ước tính: 8 phút
- Tiêu đề: "CLI-Anything: làm mọi phần mềm trở nên agent-native"
- Dàn ý:
  - Môi: Phần mềm hiện nay phục vụ con người qua giao diện đồ họa, agent khó điều khiển trực tiếp.
  - Hứa: CLI-Anything bọc phần mềm thành CLI agent-native, có đăng ký tập trung CLI-Hub và định nghĩa kỹ năng SKILL.md cho mọi harness.
  - Giải thích với sơ đồ động: phần mềm mục tiêu → harness CLI-Anything → lệnh CLI xuất JSON → agent gọi qua SKILL.md/MCP.
  - Code-demo: `pip install cli-anything-hub`, `cli-hub install <name>`, rồi agent gọi lệnh CLI (theo README, chưa chạy thử thực tế).
  - So sánh: CLI-Anything vs tự viết wrapper CLI (đăng ký tập trung + SKILL.md vs viết từng cái).
  - Lỗi hay gặp: mong mọi phần mềm đều có harness, quên giấy phép phần mềm mục tiêu.
  - Chốt: CLI-Anything phù hợp khi muốn làm nhiều phần mềm hiện có trở nên agent-native.
- Sơ đồ động cần vẽ: Phần mềm mục tiêu → harness CLI → CLI-Hub/registry → agent gọi qua SKILL.md.

## Nguồn
- https://github.com/HKUDS/CLI-Anything (README)
