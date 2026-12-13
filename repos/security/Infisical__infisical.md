# Infisical/infisical

- Link: https://github.com/Infisical/infisical
- Nhóm: security · Ngôn ngữ: TypeScript · License: NOASSERTION (đọc thêm LICENSE; bản tóm tắt ghi MIT ở một số badge, chưa xác minh rõ)
- Sao: 33,978 lúc 2026-12-13 · Release / commit mới nhất: v0.167.26 (2026-12-11)
- Đọc ngày: 2026-12-13

## Là gì
Infisical là nền tảng bảo mật cơ sở hạ tầng mã opensource: quản lý bí mật, chứng chỉ, khóa, truy cập đặc quyền và truy cập agent AI trong một nền tảng. Mục tiêu là làm công cụ bảo mật dễ tiếp cận với mọi người, không chỉ nhóm bảo mật. (Nguồn: README repo)

## Vấn đề nó giải quyết
Bí mật ứng dụng (API key, mật khẩu, chứng chỉ) thường lan truyền qua nhiều nơi và môi trường, khó quản lý tập trung và dễ rò rỉ. Infisical tập trung quản lý bí mật, chứng chỉ, khóa và PAM vào một nền tảng.

## Cách hoạt động
Infisical cung cấp: quản lý bí mật (dashboard, versioning, rotation, dynamic secrets, honey tokens), quản lý chứng chỉ (PKI nội bộ/ngoại bộ, ACME/EST/SCEP, code signing), KMS (mã hóa/giải mã, ký, KMIP), PAM (truy cập đặc quyền vào database/server, session recording, access requests), Agent Vault (agent gọi API qua proxy gắn credential thực tại ranh giới mạng, không agente nào giữ credential thật), SSO/LDAP/SCIM, audit logs, gateway, tự host. Các file quan trọng: các package trong repo, docs.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Dùng Infisical Cloud hoặc tự host qua Docker
- Cài Infisical CLI để chèn bí mật vào phát triển cục bộ và CI/CD
- SDK đa ngôn ngữ (Node, Python, Go, Ruby, Java, .NET, PHP, Rust, C++)
Yêu cầu: tự host cần PostgreSQL/Redis; có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có.

## Ví dụ cụ thể
Tạo project trên Infisical, thêm bí mật (API key, database password), rồi dùng Infisical CLI inject bí mật vào ứng dụng cục bộ hoặc CI/CD; đồng bộ bí mật tới GitHub Actions/Vercel/AWS Secrets Manager. Ví dụ chi tiết xem README mục Features.

## So sánh
| Infisical | HashiCorp Vault |
|-----------|-----------------|
| Mã mở, tự host dễ dàng, UI thân thích | Mã opensource (nh 일부), cấu hình phức tạp hơn |
| Quản lý bí mật + chứng chỉ + PAM + Agent Vault cùng lúc | Tập trung vào quản lý bí mật và mã hóa |
| Có bản đám mây (Infisical Cloud) | Chủ yếu tự host hoặc HCP Vault |

Dùng Infisical khi muốn nền tảng bảo mật dễ cài và dùng; dùng HashiCorp Vault khi cần kiểm soát chi tiết cao hơn về mã hóa.

## Hạn chế và rủi ro
- Bản tự host cần duy trì PostgreSQL/Redis và các dịch vụ phụ trợ.
- License ghi NOASSERTION trên GitHub, cần xem LICENSE và bản tóm tắt commerciale trước khi dùng trong sản phẩm.
- Báo cáo lỗi bảo mật cần xác nhận trước khi hành động (nếu dùng tính năng quét bí mật).

## Dùng được cho code-ladder?
Có. Track security: quản lý bí mật và chứng chỉ cho nhóm phát triển; hữu ích cho pipeline video về bảo mật cơ sở hạ tầng.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: security · Độ dài ước tính: 7 phút
- Tiêu đề: "Quản lý bí mật và chứng chỉ cho nhóm với Infisical"
- Dàn ý:
  - Môi: Bí mật ứng dụng (API key, mật khẩu) lan truyền qua nhiều nơi, khó quản lý tập trung.
  - Hứa: Infisical tập trung quản lý bí mật, chứng chỉ, khóa và truy cập đặc quyền vào một nền tảng mã mở.
  - Giải thích với sơ đồ động: Dashboard quản lý bí mật → secret versioning/rotation → CLI inject vào ứng dụng → đồng bộ sang CI/CD và nền tảng khác.
  - Code-demo: tạo project, thêm bí mật, dùng CLI inject vào ứng dụng cục bộ (theo README, chưa chạy thử CLI thực tế).
  - So sánh: Infisical vs HashiCorp Vault (dễ cài + UI vs cấu hình phức tạp).
  - Lỗi hay gặp: quên quay bí mật định kỳ, để bí mật trong code nguồn.
  - Chốt: Infisical giúp nhóm quản lý bí mật tập trung và an toàn hơn.
- Sơ đồ động cần vẽ: Bí mật trong Infisical → phiên bản/quay khóa → CLI inject → ứng dụng dùng bí mật.

## Nguồn
- https://github.com/Infisical/infisical (README)
