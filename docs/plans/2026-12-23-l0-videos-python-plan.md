# Plan: video L0 python/core

Spec: `docs/specs/2026-12-23-l0-videos-python.md`. Làm trên `master` như plan LLM. Q cho viết
kịch bản từ 2026-12-24, trước khi plan LLM xong; dựng video vẫn đợi LLM và theme mới.

## Việc chuẩn bị

- [x] Theme Python: tông A "xanh đêm" (Q chọn lại 2026-12-24, thay tông B), chữ rõ hơn mẫu đầu. Mẫu L0: `video-engine/out/demo/theme-python/final-L0.png`. Mọi cấp độ, FastAPI và Django dùng chung màu này.
- [x] Kiểm lại phiên bản Python ở python.org, sửa bài 001 nếu đã cũ. Ngày 2026-12-24: 3.15.3 (8/12/2026), khớp bài, không sửa.
- [x] Minh hoạ còn thiếu (hộp dán nhãn, bài 002): thay bằng cảnh `scene-3d`, 2026-12-25.

## Mỗi bài, lần lượt video ngắn rồi video dài

1. `video-script` Step 1–4: `PLAN-<fmt>.md`, lời đọc.
2. `video-storyboard` Step 5–11: `STORYBOARD-<fmt>.md`, `check_storyboard` 0 lỗi.
3. `video-build` Step 12–22: giọng, mốc từ, dựng, kiểm, render, master.
4. Cập nhật bảng dưới kèm số đo; `lesson.md` → `recorded` khi xong cả hai.

## Viết kịch bản (`sonnet-2` viết, lead duyệt)

Mỗi bài ra bốn file trong `video-engine/productions/python/core/<slug>/`: `PLAN-` và
`STORYBOARD-` cho `tiktok` và `youtube` (Step 1–10). Chưa thu giọng, chưa dựng.

Thứ tự: bài 001 (hai bản) trước, gửi lead duyệt rồi mới viết tiếp 002, 003, …

Đạt khi:

1. `fill_storyboard` rồi `check_storyboard`: 0 `[LỖI]`, 0 cảnh báo.
2. Bản dài ước 540–900 s, bản ngắn 60–180 s. Không lặp ý để cho đủ giờ.
3. Loại `beginner`: không có cảnh `code`, `terminal`, `mistake`; mỗi cảnh tối đa một dòng code.
   Ngoại lệ: cảnh chat diễn lại REPL hoặc một lỗi được ghi cả lệnh lẫn thông báo của máy.
4. Mọi con số, tên, lỗi có trong `lesson.md` hoặc `quiz.md`. Số phiên bản Python: đối chiếu
   python.org và ghi URL vào Notes của plan; lệch với bài thì báo lead, không tự sửa bài.
5. Đủ khối, cú lật và hình đời thường của bài đó trong bảng "Từng bài" của spec.
6. Mục sáng lên đúng lúc lời đọc nói tới nó, theo đúng thứ tự; mục đầu sáng trong 6 s đầu.
7. Không có hai `react` liền nhau; `react` đáp đúng ý cảnh ngay trước, lời dài ít nhất 6 chữ
   (câu quá ngắn giọng hay đọc hỏng), dưới 3 s.
8. Cảnh `board` nào cũng có tiêu đề; cảnh chat có ít nhất hai bong bóng; tiêu đề nêu số
   lượng thì khớp số mục.
9. Màu cố định cả playlist: biến là nhãn vàng (`c` 6), giá trị là món đồ xanh (`c` 1), lỗi
   `err`, đúng `ok`.
10. Bản ngắn không nhắc YouTube; lời gọi là "đầy đủ ở mô tả và bình luận". Không dùng "ví von".
11. Ký hiệu và tên trong code viết ra cách đọc trong `voiceover`; liệt kê các cách đọc đã chọn
    trong Notes của plan.
12. Bản ngắn và bản dài không chép nguyên câu của nhau, trừ tên thuật ngữ.

## Dựng video (từ 2026-12-25)

LLM L0 đã xong 24/24 nên Python bắt đầu dựng, trên `master`, từng bài một: 000 ngắn, 000 dài,
rồi 001, … tới 011; sau đó L1 012–029 theo plan L1. Bài chưa được lead mở thì không dựng.

| Vai | Người | Việc |
|---|---|---|
| Đạo diễn | lead | soát lại kịch bản, sửa storyboard, làm cảnh 3D, mở bài, duyệt cuối, commit |
| Người kiểm | `sonnet-1` (Python 000–011, 021–029), `sonnet-2` (LLM dựng lại, Python 012–020; Q thêm 2026-12-25) | giao việc, cổng 1 và cổng 2 theo `video-engine/tools/REVIEWER.md`, điền `PLAN-<fmt>.md` |
| Thợ dựng | 2 OpenCode | làm đúng `video-engine/tools/WORKER.md`, mỗi người một video |

Đạt khi qua cả hai cổng của `REVIEWER.md`, và thêm cho Python:

1. Màu là theme Python: nền xanh đêm `#0c1e31`, nhấn vàng `#FFD43B`. Thấy màu xanh ngọc của LLM là lỗi.
2. L0 không có cảnh code. L1: code trên hình trùng file nguồn, kết quả trùng `.expected`, dòng
   đang đọc sáng đúng.
3. Cảnh hỏi không lộ đáp án bằng màu, icon hay chữ.
4. Cảnh 3D (`scene-3d`): chữ đọc được trong một giây, không khối nào che chữ, nhãn chỉ đúng
   khối, khối sáng đúng lúc lời đọc nói tới.
5. Hình không đứng yên quá 9 giây trong lúc còn đọc: cảnh đáp án một chữ to cần thêm mục thứ hai
   hoặc câu kết sáng ở nửa sau. Lead sửa trước khi mở bài; người kiểm báo cảnh nào còn sót.

### Dùng 3D ở đâu

Chỉ dùng khi chiều sâu, lớp chồng, hoặc việc di chuyển giúp hiểu nhanh hơn bảng 2D; bản dài tối đa bốn cảnh, bản ngắn một cảnh.

| Bài | Cảnh 3D | Giúp hiểu điều gì |
|---|---|---|
| 000 | chồng lớp: Python, thư viện C++, GPU | một dòng ở trên, việc nặng ở lớp dưới |
| 002 | nhãn dán rời món đồ này sang món đồ khác; đổi chỗ hai biến | gán lại là chuyển nhãn, vì sao cần nhãn tạm |
| 005 | hàng khối đánh số | chỉ số bắt đầu từ 0 |
| 003 | số 42 là một khối, chuỗi "42" là hai khối | nhìn giống nhau mà khác kiểu |
| 004 | bảy khối chia hai nhóm, dư một | chia lấy phần nguyên và phần dư |
| 006 | hai khối chữ thành một khối số | ép kiểu |
| 007, 008 | bi rơi qua từng lớp điều kiện rồi dừng | nhánh đúng đầu tiên, các nhánh dưới không xét |
| 009 | hàng số của `range`, `break`, `continue` | số nào được lấy, số nào bị bỏ |
| 010 | hai nhãn trên một khối; hai khối riêng | `b = a` không chép list, `a[:]` thì có |
| 011 | các lần đoán xếp thành hàng | list nhớ lịch sử |
| 012 | tham số treo trên đối số; hai lời gọi treo trên một list | ghép theo vị trí; mặc định list bị dùng chung |
| 013 | khoá là nhãn, giá trị là khối; set giữ ba khối, bỏ ba khối | ghi đè khoá cũ, bỏ trùng |
| 014 | bốn lớp tìm tên | tìm từ trong ra ngoài |
| 015 | ba chữ xếp theo độ dài | `key` chỉ đổi thứ so sánh, không đổi phần tử |
| 027 | hai nhãn trên một đối tượng | `b = a` không tạo đối tượng mới |
| 028 | lớp con, lớp cha, kết quả | con không có thì tìm ở cha |

Lead đã soát lại kịch bản và gắn 3D cho cả 12 bài L0 (2026-12-25). Bài L1 012–029 cũng đã soát xong cùng ngày, mở để dựng sau khi 011 đạt.

Bài khác: lead quyết định khi soát kịch bản và ghi thêm vào bảng.

## Tiến độ

| Bài | Ngắn | Dài | Bằng chứng |
|---|---|---|---|
| 000 what-is-python | **xong**, 62.7 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 496.0 s, -14.0 LUFS, -3.4 dBTP, lead duyệt 2026-12-25, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 001 install-and-run | **xong**, 60.9 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 499.9 s, -14.0 LUFS, -3.7 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 002 hello-world | **xong**, 65.0 s, -14.0 LUFS, -3.7 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 564.4 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | 1 cảnh báo `new_asset_pending` (hình hộp dán nhãn, chờ lead vẽ) |
| 003 data-types | **xong**, 60.9 s, -14.0 LUFS, -3.4 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 527.1 s, -14.0 LUFS, -3.5 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 004 operators | **xong**, 64.0 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 512.5 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 005 strings | **xong**, 63.6 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 550.0 s, -14.0 LUFS, -2.8 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 006 input-and-cast | **xong**, 61.7 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 486.4 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 007 conditionals | **xong**, 60.9 s, -14.0 LUFS, -4.3 dBTP, lead duyệt 2026-12-25, chờ Q | **xong**, 488.2 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 008 match-case | **xong**, 64.7 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 514.5 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 009 loops | **xong**, 62.1 s, -14.0 LUFS, -4.6 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 494.0 s, -14.0 LUFS, -3.7 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 010 lists | **xong**, 64.5 s, -14.0 LUFS, -4.3 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 504.9 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
| 011 project-number-guess | **xong**, 66.1 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 507.9 s, -14.0 LUFS, -3.8 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` thoát 0, không in dòng nào |
