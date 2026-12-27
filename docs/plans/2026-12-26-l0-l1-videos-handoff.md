# Bàn giao: video LLM L0, Python L0 và L1 (dựng xong 2026-12-27)

Đọc file này trước, rồi tới bảng tiến độ trong plan. Bảng tiến độ là trạng thái thật; báo cáo
của worker không được tính là bằng chứng.

- Python L0: `docs/specs/2026-12-23-l0-videos-python.md`, `docs/plans/2026-12-23-l0-videos-python-plan.md`
- Python L1: `docs/specs/2026-12-24-l1-videos-python.md`, `docs/plans/2026-12-24-l1-videos-python-plan.md`
- LLM L0: `docs/plans/2026-12-23-l0-videos-llm-plan.md`

## 1. Đang ở đâu

Đủ 62/62 video đã được lead duyệt, không còn bản nào phải dựng. Việc còn lại là của Q (mục 6).

| Phần | Bài | Trạng thái |
|---|---|---|
| LLM L0 | 000–012, cả hai bản | xong, chờ Q xem |
| Python L0 | 000–011, cả hai bản | xong, chờ Q xem |
| Python L1 | 012–029, cả hai bản | xong, chờ Q xem |

Đổi trong đợt cuối (2026-12-27):

- Cảnh `code` bản 9:16: chữ kết quả to lên cả khi xuống hàng, dòng code cao hơn khi chương trình ngắn.
- Cảnh `scene-3d`: nhãn không còn bị cắt ở mép trên khi khối bay vào. Bản dài 026 và 027 dựng trước chỗ
  sửa này nên nhãn vẫn bị cắt khoảng nửa giây.
- `frame_check` nhanh hơn khoảng 30 lần, số đo như cũ.
- Sơ đồ trên web đã xuất lại từ kịch bản mới (`npm run scenes` trong `web/`).

## 2. Làm tiếp

Không có việc nào đang chờ. Đợt sau (track hoặc mức khác) cần Q chọn; các mục 3–5 vẫn dùng được.

## 3. Ai làm gì

| Vai | Người | Ghi chú |
|---|---|---|
| Lead, đạo diễn | phiên Claude chính | sửa kịch bản, duyệt cuối, commit. Bước 22 luôn để `waiting-Q` |
| Dựng và kiểm | `sonnet-1`, `sonnet-2` (SendMessage) | cổng 1 và 2 theo `REVIEWER.md`; không commit |
| Việc nhỏ | hai OpenCode qua `hc send` | model miễn phí, hay báo xong sai |

- Phiên mới: gửi cho người kiểm file này, `video-engine/tools/GOAL.md` (mục tiêu, tiêu chí đạt, giới
  hạn) và `REVIEWER.md`; gửi thợ dựng `WORKER.md`. Tìm terminal bằng `hc ls --table`; id đổi theo phiên.
- Phiên Claude tự đổi tên khi chạy: trước mỗi `SendMessage` hỏi `ListAgents` và dò theo ref trong ngoặc vuông.
- Giao OpenCode một lệnh trọn vẹn. Muốn chờ tải máy thì đặt vòng chờ vào chính lệnh:
  `until awk '{exit !($1<25)}' /proc/loadavg; do sleep 15; done; <lệnh>`. Chỉ tin khi thấy `BUILD OK` hoặc `RENDER OK`.
- Mỗi lúc một render (công cụ tự xếp hàng), tối đa hai bản dài cùng thu giọng.
- Xem `pgrep -af video.sh` trước khi giục render: ngày 2026-12-26 một tin giục làm 012 dài render hai lần.
- Ước lượng đo được: thu giọng một bản dài 20–25 phút khi hai bản chạy cùng lúc, render bản dài khoảng 14 phút.

## 4. Lệnh

```sh
cd video-engine/tools
./video.sh build  python/core 022-virtualenv-and-pip youtube     # giọng, cảnh, kiểm
./video.sh render python/core 023-uv-basics tiktok               # MP4, kiểm khung, âm lượng, phụ đề
./lead.sh see     python/core 023-uv-basics tiktok               # ảnh ghép cả bài + câu nghe lệch lời
./lead.sh snap    python/core youtube 012:7 012:33               # xem thử vài cảnh, không cần dựng
./lead.sh approve python/core 023-uv-basics tiktok 2026-12-24-l1-videos-python-plan.md "đã xem gì"
uv run python -m video_tools.clean_done python/core 023-uv-basics tiktok youtube --delete
```

- `approve` đo lại file, ghi `PLAN`, `INDEX.md` và bảng tiến độ, commit ở cả hai repo, rồi dọn
  ảnh soát của bản đó. Khi máy đang render nó mất vài phút.
- `approve` không thêm file mới trong `snippets/`: tự `git add` từng file.
- Khi cả hai bản đã duyệt: đổi `lesson.md` sang `status: recorded`, commit, rồi chạy `clean_done`.
- Không dùng `git clean -x`: file WAV không vào git.
- Luôn chạy `lead.sh see` trước khi duyệt.

## 5. Quy tắc

Giới hạn dùng để chấm nằm ở `video-engine/tools/REVIEWER.md`; mới nhất là 8o (thẻ đáp án sáng ít
nhất 3 giây) và 8p (chat có bốn dòng "you" thì dùng `rows`). Ngoài ra:

- Dòng code trong video ngắn tối đa 39 ký tự; dài hơn thì báo lead, không tự sửa code.
- Giữ cảnh `code` trong video L1, không thay bằng `rows`.
- Soát lại số và giờ trong lời đọc: 021 ngắn từng nói "muộn" trong khi đúng là "sớm".
- Câu hỏi, khoảng dừng, đáp án và khi nào dùng 3D: `docs/video-style.md`.
- Cổng 1 bản ngắn: cảnh trong mục "sparse pictures" dưới 0,60 quá 3 giây thì sửa trước khi render (013 và 024 từng trượt).
- Trước lần build đầu, chia vệt sáng code theo ý và thêm `code.beats` (8j): lỗi hay gặp nhất của bản dài.
- Bảng `flow` có mục ngang hàng thì đổi sang `rows` trước khi build (8g).
- Sau build, cảnh bản dài có thể tụt dưới 10 giây và chặn lần build sau: thêm `- hold: 1s`, sửa `duration`.
- Khoảng lặng khoảng 1,05 giây ngay trước intro có ở mọi bản dài: chấp nhận.
- Trước bản dài chỉ thu lại câu `react` và câu `khop` dưới 50 %. Máy nghe sai một từ ở mọi cảnh (venv, dict) thì không thu lại.

## 6. Chờ Q

- Xem các video đã duyệt (cột "chờ Q" trong bảng tiến độ).
- Nghe các từ mà máy nghe sai, lead không tự nghe được: "R E P L" (Python 001 dài, khoảng 3:31),
  "bịa" (LLM 003 dài, 2:12), "bún chả" (LLM 007 dài, cảnh 18), "Đăng rồi" (LLM 010 dài, 6:36),
  "Đèn vẫn sáng" (LLM 012 dài, 3:38), "trừ" (Python 009 ngắn), "sao chép" (Python 010 ngắn),
  "Số bí mật" (Python 011 ngắn, 0:50), "Đổi nhãn", `replace`, `astimezone` (Python 021 ngắn, 0:33),
  "nhầm Python" (Python 022 ngắn, 0:34).
- Nghe thêm, từ ngày 2026-12-26: "dict" nghe thành "dick" (Python 013 ngắn, 0:31, và nhiều bài), "venv" nghe
  thành "ven" (022 dài), "Máy giữ nhà" (022 dài, 1:21), "httpx" và "uv run" (023 ngắn), "đâu" (023 dài, 6:36),
  "tiếng động" (024 ngắn, 0:28), "raise for status" và "Key Error" (025 ngắn), "giỏ hàng" (012 dài, cảnh 43),
  "Gọn một chỗ, đỡ lo cả chương trình" (025 dài, 3:54), "Đưa kết quả chứ đâu đưa hàm" (014 dài, 4:24).
- Nghe thêm, từ ngày 2026-12-27. Bản ngắn: "lặp" (026, cảnh 8), "chứ đâu" (015, cảnh 6), "một trăm, hai mươi và ba"
  (015, cảnh 8), "trùng" (017, cảnh 6), "w" (019, mọi cảnh), "lệch" (029, cảnh 8), "nhầm" (016, cảnh 6).
  Bản dài: 015 cảnh 38 và 51, 017 cảnh 5 ("ceil"), 018 cảnh 10 và 40, 019 cảnh 18, 20, 42 và 44, 020 cảnh 8, 13 và 35,
  026 cảnh 19 và 40, 027 cảnh 9, 028 cảnh 8, 15 và 37 ("isinstance"), 029 cảnh 32 và 44 ("except").
- Các bản dài ra 8,6–9,8 phút, dưới mức nhắm 10 phút nhưng trên mức tối thiểu 8 phút; lead không kéo dài thêm.
- LLM 005 (khung 4D) dùng nguồn CC BY-NC-SA 4.0: không bật kiếm tiền cho video này.
