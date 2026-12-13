# cloudflare/security-audit-skill

- Link: https://github.com/cloudflare/security-audit-skill
- Nhóm: security · Ngôn ngữ: JavaScript · License: MIT
- Sao: 86,750 lúc 2026-12-13 · Release / commit mới nhất: (chưa xác minh — không có release trên GitHub)
- Đọc ngày: 2026-12-13

## Là gì
security-audit-skill là kỹ năng của coding agent biến agent thành kiểm toán viên bảo mật. Nó kiểm toán toàn bộ codebase, kiểm tra từng thay đổi trong CI so với kết quả kiểm toán, và có thể đi sâu bằng luồng sáu giai đoạn của các agent riêng biệt sao chép lại phát hiện trong sandbox. Kỹ năng này là điểm khởi đầu của hệ thống khai thác lỗ hổng bảo mật fleet-wide của Cloudflare. (Nguồn: README repo)

## Vấn đề nó giải quyết
Kiểm toán bảo mật thủ công tốn thời gian và đòi hỏi chuyên môn cao; các nhóm cần cách tự động để tìm lỗ hổng trong code và theo dõi từng thay đổi trong CI.

## Cách hoạt động
Agent chọn luồng từ yêu cầu (guidance mode, full audit/diff review/six-phase audit). Trong full audit: chia file thành đơn vị, mỗi agent review một đơn vị song song, sau đó có second check mỗi phát hiện, cross-unit pass, và các pass khuyên (dependency check, lifecycle, entry points, history, variants, chains). Đầu ra: FINAL-REPORT.md, final.json, findings.json, SARIF, baseline.json. Các file quan trọng: `SKILL.md`, `UNIT-REVIEW.md`, `DIFF-REVIEW.md`, `unit-review/`, `diff-review/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill`
- Copy thư mục kỹ năng vào skills directory của harness (OpenCode: `~/.config/opencode/skills/`, Claude Code: `~/.claude/skills/`, Codex: `~/.codex/skills/`)
- Yêu cầu: coding agent có sub-agents (OpenCode/Claude Code/Codex/Pi), Node 18+, git

Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là kỹ năng agent, không cần GPU).

## Ví dụ cụ thể
Nhắn agent: "security audit this codebase" → agent lập kế hoạch, chạy kiểm toán, xuất báo cáo lỗi bảo mật kèm đường tấn công qua code, ảnh hưởng và cách sửa, cùng verdict của kiểm tra độc lập. Ví dụ chi tiết xem README mục Usage.

## So sánh
| security-audit-skill | Quét bảo mật truyền thống |
|----------------------|---------------------------|
| Dùng agent đọc code, không chạy code mặc định | Thường chạy quét tĩnh/động tự động |
| Có second check độc lập và cross-unit pass | Thường chỉ báo suspected |
| Output báo cáo có căn cứ (attack path qua code) | Output thường là danh sách cảnh báo |

Dùng security-audit-skill khi muốn agent tự động kiểm toán codebase và theo dõi thay đổi trong CI; dùng quét truyền thống khi cần quét nhanh nhiều repository.

## Hạn chế và rủi ro
- Findings là strong leads từ đọc code, không phải chứng minh; cần xác nhận trước khi hành động.
- Hai lần chạy có thể tìm ra các lỗi khác nhau; đối với code quan trọng nên chạy hai lần hoặc thêm second pass.
- License MIT, dùng được tự do.

## Dùng được cho code-ladder?
Có. Track security: học cách kiểm toán bảo mật codebase bằng agent; hữu ích cho pipeline video về bảo mật phần mềm.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: security · Độ dài ước tính: 7 phút
- Tiêu đề: "Kiểm tra bảo mật codebase bằng AI agent skill của Cloudflare"
- Dàn ý:
  - Môi: Kiểm tra bảo mật code bằng tay tốn thời gian và cần chuyên môn cao.
  - Hứa: security-audit-skill biến coding agent thành kiểm toán viên bảo mật tự động, kiểm tra toàn bộ codebase và từng thay đổi trong CI.
  - Giải thích với sơ đồ động: chia file thành đơn vị → mỗi agent review đơn vị → second check → cross-unit pass → báo cáo findings.
  - Code/demo: nhắn agent "security audit this codebase", xem báo cáo FINAL-REPORT.md (theo README, chưa chạy thử agent thực tế).
  - So sánh: security-audit-skill vs quét bảo mật truyền thống (đọc code agent vs chạy quét tự động).
  - Lỗi hay gặp: coi findings là chứng minh lỗi thực sự, hành động trước khi xác nhận.
  - Chốt: Dùng để tìm strong leads bảo mật, sau đó xác nhận kỹ trước khi sửa.
- Sơ đồ động cần vẽ: Codebase → chia đơn vị → nhiều agent review song song → second check độc lập → báo cáo cuối.

## Nguồn
- https://github.com/cloudflare/security-audit-skill (README)
