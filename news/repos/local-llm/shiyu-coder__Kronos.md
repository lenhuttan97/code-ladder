# shiyu-coder/Kronos

- Link: https://github.com/shiyu-coder/Kronos
- Nhóm: local-llm · Ngôn ngữ: Python · License: MIT
- Sao: 48,932 lúc 2026-12-13 · Release / commit mới nhất: (chưa xác minh — không có release trên GitHub)
- Đọc ngày: 2026-12-13

## Là gì
Kronos là mô hình foundation mã mở đầu tiên dành cho dữ liệu nến tài chính (K-lines), được huấn luyện trên dữ liệu từ hơn 45 sàn giao dịch trên toàn thế giới. Nó là họ các mô hình decoder-only, tiền huấn luyện riêng cho "ngôn ngữ" của thị trường tài chính, phù hợp với đặc điểm nhiều tiếng ồn của dữ liệu tài chính. Dùng trình tokenizer chia dữ liệu K-line nhiều chiều (OHLCV) thành token phân cấp, sau đó dùng Transformer tự hồi quy được tiền huấn luyện trên các token này để phục vụ nhiều tác vụ định lượng khác nhau. (Nguồn: README repo)

## Vấn đề nó giải quyết
Các mô hình dự báo chuỗi thời gian thường dùng cho dữ liệu thường, không tối ưu cho dữ liệu nến tài chính với tiếng ồn cao và đặc trưng đa chiều (OHLCV). Kronos giải quyết bằng cách xây dựng mô hình chuyên biệt cho chuỗi nến.

## Cách hoạt động
Hai giai đoạn: (1) tokenizer chuyên biệt biến dữ liệu K-line liên tục đa chiều thành token phân cấp rời rạc; (2) Transformer lớn tự hồi quy được tiền huấn luyện trên các token đó. Mô hình có các phiên bản Kronos-mini (4.1M params), Kronos-small (24.7M), Kronos-base (102.3M), Kronos-large (499.2M, chưa mã mở). Dùng lớp `KronosPredictor` để tải tokenizer và model, chuẩn bị dữ liệu lịch sử và mốc thời gian tương lai, rồi gọi `predict()` để sinh dự báo OHLCV. Nguồn quan trọng: `model/`, `examples/prediction_example.py`, `finetune/`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Cài Python 3.10+, rồi `pip install -r requirements.txt`
- Tải tokenizer và model từ Hugging Face Hub (`NeoQuasar/Kronos-Tokenizer-base`, `NeoQuasar/Kronos-small`)
- Dùng `KronosPredictor(model, tokenizer, max_context=512)` và gọi `predict(df, x_timestamp, y_timestamp, ...)`

Yêu cầu: Python 3.10+, pandas, torch, v.v. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có cho dự báo nhỏ, nhưng cần GPU để nhanh.

## Ví dụ cụ thể
Input: DataFrame `df` có cột ['open','high','low','close', volume, amount], x_timestamp (lịch sử), y_timestamp ( tương lai), pred_len=120.
Output: DataFrame `pred_df` chứa các giá trị dự báo open/high/low/close/volume/amount theo mốc y_timestamp. Ví dụ chi tiết xem README mục Getting Started.

## So sánh
| Kronos | Prophet |
|--------|---------|
| Dành cho dữ liệu nến tài chính (OHLCV), Transformer | Dành cho chuỗi thời gian doanh nghiệp chung |
| Có phiên bản nhỏ đến lớn (4.1M đến 499.2M params) | Một mô hình thống kê đơn giản |
| Cần dữ liệu nến lịch sử | Dễ dùng cho dữ liệu doanh nghiệp |

Dùng Kronos khi cần dự báo giá tài chính từ dữ liệu nến; dùng Prophet khi cần dự báo chuỗi thời gian doanh nghiệp đơn giản.

## Hạn chế và rủi ro
- Kết quả dự báo là tín hiệu thô, không phải hệ thống giao dịch production; cần quản lý rủi ro và chi phí giao dịch.
- License MIT, dùng được tự do.
- Kronos-large chưa mã mở (chỉ Kronos-mini/small/base).

## Dùng được cho code-ladder?
Có. Track llm: ứng dụng mô hình Transformer cho dữ liệu tài chính, hữu ích cho pipeline video về AI và tài chính/định lượng.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Dự báo giá tài chính bằng mô hình foundation Kronos"
- Dàn ý:
  - Môi: Muốn dự báo giá chứng khoán/tiền điện tử nhưng các mô hình thông thường không tối ưu cho dữ liệu nến.
  - Hứa: Kronos là mô hình foundation đầu tiên dành riêng cho dữ liệu nến tài chính, huấn luyện trên hơn 45 sàn.
  - Giải thích với sơ đồ động: tokenizer OHLCV thành token phân cấp → Transformer tự hồi quy → dự báo giá tương lai.
  - Code/demo: dùng `KronosPredictor.predict(...)` với dữ liệu nến lịch sử (theo README, chưa chạy thử thực tế).
  - So sánh: Kronos vs Prophet (dữ liệu nến tài chính vs chuỗi thời gian doanh nghiệp).
  - Lỗi hay gặp: coi dự báo như lời khuyên đầu tư, bỏ qua quản lý rủi ro.
  - Chốt: Kronos là công cụ nghiên cứu định lượng, không phải hệ thống giao dịch tự động.
- Sơ đồ động cần vẽ: Dữ liệu K-line (OHLCV) → tokenizer phân cấp → Transformer → đầu ra dự báo giá.

## Nguồn
- https://github.com/shiyu-coder/Kronos (README)
