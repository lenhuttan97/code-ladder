# Bàn giao: video LLM L0, Python L0 và L1 (dừng ngày 2026-12-26)

> **Chạy tiếp từ 2026-12-26 08:40** (Q): `sonnet-1` kiểm và `t36` dựng Python, `sonnet-2` kiểm và
> `t37` dựng LLM; đi đúng thứ tự bài (Python 001, 002, 003, 004, 006, 007 dài, rồi 008…). Hai việc
> soát ở mục 2 đã xong cho 008–029, lead tự làm. Trạng thái từng bài: bảng tiến độ trong plan.

Đọc file này trước, rồi tới bảng tiến độ trong ba plan. Bảng tiến độ là trạng thái thật;
báo cáo của worker không được tính là bằng chứng.

- Python L0: `docs/specs/2026-12-23-l0-videos-python.md`, `docs/plans/2026-12-23-l0-videos-python-plan.md`
- Python L1: `docs/specs/2026-12-24-l1-videos-python.md`, `docs/plans/2026-12-24-l1-videos-python-plan.md`
- LLM L0: `docs/plans/2026-12-23-l0-videos-llm-plan.md`

## 1. Đang ở đâu

| Phần | Xong (lead duyệt, chờ Q xem) | Còn lại |
|---|---|---|
| Python | 10/60: ngắn 000–007; dài 000, 005 | 50: dài 001–004, 006, 007; cả hai bản 008–029 |
| LLM dựng lại | 2/14: dài 001, 002 | 12: dài 003–012, ngắn 009 và 011. File trong `out/` của các bài này là bản cũ |

Mọi kịch bản còn lại đã được lead soát. Chưa push lên remote; chỉ push khi Q bảo.

### Bài đang dở

| Bài | Trạng thái | Việc tiếp theo |
|---|---|---|
| Python 003 dài | build xong kịch bản mới, cổng 1 đạt | render. MP4 trong `out/` lúc 00:32 là bản cũ, đừng duyệt |
| Python 004 dài | bản build 00:33 theo kịch bản cũ | build lại, rồi render |
| Python 006 dài | bản build cũ | thu lại cảnh `react` 18, 30, 37, build lại, render |
| Python 007 dài | bản build cũ, các câu `react` đã thu lại | build lại, render |
| Python 001, 002 dài | MP4 cũ thiếu đáp án ở "Ôn nhanh" | build và render lại, sau 007 |
| LLM 003 dài | chưa build lại | thu lại cảnh 22 ("Sai một câu, đổ cả đoạn!") và 37 ("Bàn mình cũng bừa y vậy!"), rồi build |
| LLM 005 dài | chưa build lại | nghe lại cảnh 18 và 44; đọc vẫn vấp thì đổi lời |
| LLM 004, 006–012 dài | kịch bản mới, chưa build | build sẽ thu các câu mới; số cảnh đã dịch so với bản cũ |

## 2. Làm tiếp theo thứ tự này

1. Python dài 003, 004, 006, 007, rồi 001 và 002 (`sonnet-1`).
2. LLM dài theo thứ tự bài tới 012, rồi ngắn 009 và 011 (`sonnet-2`). Q đã xem bản cũ của 011
   và nói không cần ưu tiên.
3. Python 008–011 cả hai bản, rồi L1: `sonnet-2` làm 012–020, `sonnet-1` làm 021–029.
4. Bài 012 là bài đầu có cảnh code: lead xem ảnh trước khi render.

Trước khi dựng 008–011 và 021–029, lead phải xong hai việc soát:

- **Đáp án đủ trên hình:** đã soát và sửa 000–020. Còn 021–029: phiếu ở
  `video-engine/out/review/hoidap/`, cách làm ở `TASK.md` trong đó, `t36` ghi `<nnn>-kq.md`.
- **Lời khớp hình:** 012–025 đã soát. 008–011 và 026–029 do `t37` đọc, chưa tin được: giao
  `t36` đọc lại theo `video-engine/out/review/bang/TASK.md`.

`video-engine/out/` không vào git. Mất phiếu thì tạo lại bằng `video_tools.answer_pairs`.

## 3. Ai làm gì

| Vai | Người | Ghi chú |
|---|---|---|
| Lead, đạo diễn | phiên Claude chính | sửa kịch bản, duyệt cuối, commit. Bước 22 luôn để `waiting-Q` |
| Dựng và kiểm | `sonnet-1`, `sonnet-2` (SendMessage) | cổng 1 và 2 theo `REVIEWER.md`; không commit |
| Việc nhỏ | OpenCode `t36` (tốt), `t37` (hay báo xong sai) qua `hc send` | chỉ đọc và ghi phiếu; lead kiểm lại |

Lúc dừng, phiên của `sonnet-1`, `sonnet-2` và `t36` đã đóng. Mở phiên mới thì gửi cho họ file này
cùng `video-engine/tools/REVIEWER.md` (người kiểm) hoặc `WORKER.md` (thợ dựng).
Id terminal đổi theo phiên: tìm bằng `hc ls --table`. Cả hai sonnet chạy chung tối đa 2 lệnh
nặng cùng lúc, 3 khi tải máy dưới 12.

## 4. Lệnh

```sh
cd video-engine/tools
./video.sh build  python/core 003-data-types youtube     # giọng, cảnh, kiểm
./video.sh render python/core 003-data-types youtube     # MP4, kiểm khung, âm lượng, phụ đề
./lead.sh see     python/core 003-data-types youtube     # ảnh ghép cả bài + câu nghe lệch lời
./lead.sh snap    python/core youtube 012:7 012:33       # xem thử vài cảnh, không cần dựng
./lead.sh approve python/core 003-data-types youtube 2026-12-23-l0-videos-python-plan.md "đã xem gì"
uv run python -m video_tools.clean_done python/core 003-data-types tiktok youtube --delete
```

- `approve` đo lại file, ghi `PLAN`, `INDEX.md` và bảng tiến độ, commit ở cả hai repo, rồi dọn
  ảnh soát của bản đó. Chạy ở nền: khi máy đang render nó mất vài phút.
- `clean_done` cho cả hai bản chỉ chạy khi cả hai đã duyệt bản mới. Không dùng `git clean -x`:
  file WAV không vào git, chỉ có trên máy này.
- Luôn chạy `lead.sh see` trước khi duyệt. LLM 001 từng được duyệt khi còn một câu bị méo.

## 5. Quy tắc mới, áp dụng cho mọi track

Nằm ở `docs/video-style.md`:

- **"Câu hỏi, khoảng dừng và đáp án":** dừng 1–2 giây có tiếng đồng hồ nhỏ, đáp án ở cảnh
  riêng ngay sau, hỏi mấy món đáp đủ từng ấy món cả trong lời lẫn trên hình.
- **"Khi nào dùng 3D":** ý nào hợp `stack`, ý nào hợp `boxes`, khi nào không dùng, giới hạn.

`AGENTS.md` và skill `video-storyboard` đều trỏ tới hai mục này.

## 6. Chờ Q

- Xem các video đã duyệt (cột "chờ Q" trong bảng tiến độ).
- Quyết định khi nào push: `master` hơn remote khoảng 40 commit.
