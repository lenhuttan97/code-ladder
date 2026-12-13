# p-e-w/heretic

- Link: https://github.com/p-e-w/heretic
- Nhóm: local-llm · Ngôn ngữ: Python · License: AGPL-3.0 (hoặc phiên bản sau)
- Sao: 46,977 lúc 2026-12-13 · Release / commit mới nhất: v2.1.0 (2026-11-08)
- Đọc ngày: 2026-12-13

## Là gì
Heretic là công cụ chỉnh sửa hành vi mô hình ngôn ngữ mà không cần đào tạo (training-free). Dựa trên các kỹ thuật toán học (abliteration và Arbitrary-Rank Ablation/ARA), Heretic thay đổi hành vi của model dựa trên các mẫu prompt tương phản và các hàm chấm điểm (scorer), thay vì phải huấn luyện lại tốn kém. Mặc định, Heretic thực hiện việc gỡ kiểm duyệt / hạn chế lời cự tuyệt (refusal suppression). Repo hiện đã được archive (chỉ đọc). (Nguồn: README repo)

## Vấn đề nó giải quyết
Thay đổi hành vi của một mô hình ngôn ngữ lớn thường đòi hỏi đào tạo lại với chi phí tính toán cao, chỉ những công ty có nguồn lực lớn mới làm được. Heretic cho phép điều chỉnh hành vi model (hạn chế từ chối, giảm slop, giảm sycophancy, v.v.) trong một buổi chiều trên máy chơi game cá nhân.

## Cách hoạt động
Heretic tải model, sau đó dùng trình tối ưu hóa siêu tham số TPE (thuộc Optuna) tìm một tập tham số chuyển cho trình biến đổi (modifier), nhằm giảm hoặc tăng các điểm số có thể cấu hình (ví dụ tỷ lệ từ chối, độ lệch KL). Nó đi kèm hai modifier: ARA (mặc định) và directional ablation/abliteration. Các hàm chấm điểm do plugin scorer cung cấp (`src/heretic/scorer.py`, `keyword_rate.py`, `kl_divergence.py`). Các file quan trọng: `src/heretic/modifier.py`, `src/heretic/scorer.py`, `config.default.toml`.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- `pip install -U heretic-llm`
- `heretic Qwen/Qwen3-4B-Instruct-2507` (thay bằng model bạn muốn xử lý)
- Sau khi xong, chọn lưu model, tải lên Hugging Face, chat thử, hoặc chạy benchmark

Yêu cầu: Python 3.10+, PyTorch 2.6+, phần cứng phù hợp (GPU khuyến nghị). Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có, nhưng xử lý rất chậm.

## Ví dụ cụ thể
Input: `heretic Qwen/Qwen3-4B-Instruct-2507`
Output: Sau 30-40 phút (trên RTX 3090), Heretic xử lý xong và hỏi bạn muốn lưu model, tải lên HF, chat thử, hay chạy benchmark. Ví dụ chi tiết xem README mục Usage.

## So sánh
| Heretic | abliterator.py |
|---------|----------------|
| Tuỳ chỉnh nhiều khía cạnh hành vi qua các config (slop, humor, sycophancy…) | Chủ yếu gỡ kiểm duyệt/refusal |
| Có hệ thống plugin scorer và modifier tùy chỉnh | Code đơn giản hơn, ít tính năng |
| Được viết lại từ đầu, không tái sử dụng code dự án khác | Dự án độc lập khác |

Dùng Heretic khi muốn nhiều tuỳ chọn điều chỉnh hành vi model; dùng abliterator.py khi chỉ cần phương pháp gỡ kiểm duyệt đơn giản.

## Hạn chế và rủi ro
- Repo đã archive (không được bảo trì tích cực).
- Công cụ nhắm đến việc gỡ kiểm duyệt/refusal suppression, nội dung nhạy cảm; chỉ mô tả trung tính cách hoạt động, KHÔNG đưa ra hướng dẫn tấn công hay bypass bảo mật.
- License AGPL-3.0 (copyleft), cần tuân thủ nếu phân phối lại.
- Kết quả tùy phần cứng; xử lý mô hình lớn tốn thời gian.

## Dùng được cho code-ladder?
Có, với giới hạn. Track llm: hữu ích để hiểu nguyên lý can thiệp hành vi mô hình ngôn ngữ (steering) từ góc nghiên cứu; video phải góc "cách hoạt động" và hiểu hành vi model để bảo vệ, KHÔNG hướng dẫn bỏ kiểm duyệt.

## Ý tưởng video
- Loại: tech · Level: L3 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Heretic điều chỉnh hành vi LLM mà không cần đào tạo lại"
- Dàn ý:
  - Môi: Thay đổi hành vi model LLM thường đòi hỏi đào tạo lại tốn kém, chỉ công ty lớn mới làm được.
  - Hứa: Heretic dùng kỹ thuật toán học để điều chỉnh hành vi model trong một buổi chiều trên máy cá nhân, không cần retrain.
  - Giải thích với sơ đồ động: tải model → trình tối ưu TPE tìm tham số modifier → giảm/tăng điểm số scorer (tỷ lệ từ chối, KL divergence) → xuất model đã điều chỉnh.
  - Code/demo: `pip install -U heretic-llm` và `heretic <model>` (mô tả theo README, chưa chạy thử trên máy).
  - So sánh: Heretic vs abliterator.py (đa chế độ điều chỉnh vs chỉ gỡ kiểm duyệt).
  - Lỗi hay gặp: bỏ qua yêu cầu phần cứng, mong xử lý model lớn nhanh trên CPU.
  - Chốt: Heretic thích hợp nghiên cứu cách can thiệp hành vi model; phải dùng có trách nhiệm, không dùng để bỏ kiểm duyệt trái phép.
- Sơ đồ động cần vẽ: Luồng model → modifier (ARA/abliteration) → optimizer TPE → scorer → model đầu ra đã điều chỉnh.

## Nguồn
- https://github.com/p-e-w/heretic (README)
