# Bàn giao: video LLM L0, Python L0 và L1 (dừng 2026-12-26, 16:50)

Đọc file này trước, rồi tới bảng tiến độ trong plan. Bảng tiến độ là trạng thái thật; báo cáo
của worker không được tính là bằng chứng.

- Python L0: `docs/specs/2026-12-23-l0-videos-python.md`, `docs/plans/2026-12-23-l0-videos-python-plan.md`
- Python L1: `docs/specs/2026-12-24-l1-videos-python.md`, `docs/plans/2026-12-24-l1-videos-python-plan.md`
- LLM L0: `docs/plans/2026-12-23-l0-videos-llm-plan.md`

## 1. Đang ở đâu

Đợt này có 62 video, đã duyệt 30, còn 32. Tất cả đều là Python L1.

| Phần | Xong (lead duyệt, chờ Q xem) | Còn lại |
|---|---|---|
| LLM L0 | đủ 000–012, cả hai bản | không |
| Python L0 | đủ 000–011, cả hai bản | không |
| Python L1 | 012 ngắn, 021 cả hai bản, 022 ngắn | 012 dài; 013–020; 022 dài; 023–029 |

Mọi kịch bản còn lại đã được lead soát.

### Bài đang dở

| Bài | Trạng thái | Việc tiếp theo |
|---|---|---|
| Python 023 ngắn | build xong; lần render bị ngắt, file dở đã xoá | render lại |
| Python 022 dài | bản build 16:22, các câu có ".venv" chưa thu lại | thu lại các câu đó, build lại, báo cổng 1 cho lead, render |
| Python 012 dài | kịch bản đã sửa, chưa build | build, báo cổng 1, render |

Dự án build của 022 dài và 023 ngắn (`youtube/`, `tiktok/`, `assets/`) chưa commit. Chúng vào
git khi video được duyệt; giọng WAV chỉ có trên máy này.

## 2. Làm tiếp theo thứ tự này

1. Python 023 ngắn, 022 dài, 023 dài, rồi 024–029 (`sonnet-1`).
2. Python 012 dài, rồi 013–020 (`sonnet-2`).

Q muốn đi từng bài: xong cả hai bản của một bài rồi mới sang bài sau.

## 3. Ai làm gì

| Vai | Người | Ghi chú |
|---|---|---|
| Lead, đạo diễn | phiên Claude chính | sửa kịch bản, duyệt cuối, commit. Bước 22 luôn để `waiting-Q` |
| Dựng và kiểm | `sonnet-1`, `sonnet-2` (SendMessage) | cổng 1 và 2 theo `REVIEWER.md`; không commit |
| Dự phòng | `sonnet-3` | Q cho dùng từ 2026-12-26, chưa nhận việc nào |
| Việc nhỏ | OpenCode `t36`, `t37` qua `hc send` | `t36` hết lượt miễn phí ngày 2026-12-26; `t37` hay báo xong sai |

- Phiên mới: gửi cho họ file này cùng `video-engine/tools/REVIEWER.md` (người kiểm) hoặc
  `WORKER.md` (thợ dựng). Tìm terminal bằng `hc ls --table`; id đổi theo phiên.
- Giao OpenCode một lệnh chạy ngay, không bảo chờ tải máy. Chỉ tin khi thấy `BUILD OK` hoặc
  `RENDER OK`.
- Mỗi lúc một render. Chỉ chạy lệnh nặng khi tải máy 1 phút dưới 25.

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

## 6. Chờ Q

- Xem các video đã duyệt (cột "chờ Q" trong bảng tiến độ).
- Nghe các từ mà máy nghe sai, lead không tự nghe được: "R E P L" (Python 001 dài, khoảng 3:31),
  "bịa" (LLM 003 dài, 2:12), "bún chả" (LLM 007 dài, cảnh 18), "Đăng rồi" (LLM 010 dài, 6:36),
  "Đèn vẫn sáng" (LLM 012 dài, 3:38), "trừ" (Python 009 ngắn), "sao chép" (Python 010 ngắn),
  "Số bí mật" (Python 011 ngắn, 0:50), "Đổi nhãn", `replace`, `astimezone` (Python 021 ngắn, 0:33),
  "nhầm Python" (Python 022 ngắn, 0:34).
- LLM 005 (khung 4D) dùng nguồn CC BY-NC-SA 4.0: không bật kiếm tiền cho video này.
