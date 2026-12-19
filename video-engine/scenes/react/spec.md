# Spec: `react`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Khoảnh khắc hài hoặc bất ngờ 2–3 s: người dẫn (mascot cả người) làm một biểu cảm kèm một câu chữ ngắn. TikTok dùng một lần mỗi video; YouTube khoảng mỗi 60–90 s. Kênh giữ faceless: mascot chỉ xuất hiện ở cảnh này, `hook` (wave) và `cta` (wave); không đặt trong cảnh sơ đồ hay code.

## Slots (from catalog)
- `react.pose` — `enum`, bắt buộc: `happy | surprised | thinking | oops | cheer | shrug | point | think`. Mẫu: `surprised`.
- `react.caption` — `text`, bắt buộc, tối đa 2 dòng. Bọc một từ khoá trong `*dấu sao*` để tô accent (không bắt buộc). Mẫu: `"Ủa, sao lại ra *3*?"` (pose `surprised`); demo gallery dùng cặp `cheer` + `"Chạy *rồi*!"` và `shrug` + `"Chạy được là *được*"`.

Ánh xạ enum sang file trong `scenes/hyperframes/react/mascot/` (bản sao của `brand/mascot/full/`; không sửa tay, sinh lại bằng `brand/build_mascot.py`):

| `react.pose` | File | Ghi chú |
|---|---|---|
| `happy` | `cheer.svg` | khuôn mặt cười, gần nhất |
| `surprised` | `point.svg` | thiếu pose toàn thân `surprised` trong `brand/build_mascot.py` (chưa sửa); `point` có miệng mở, không cười nên gần ngạc nhiên hơn `cheer`. Cần thêm pose thật vào `build_mascot.py` |
| `thinking` | `think.svg` | |
| `oops` | `shrug.svg` | mặt oops (mồ hôi) sẵn trong pose; pose toàn thân `oops` riêng cũng chưa có |
| `cheer` | `cheer.svg` | |
| `shrug` | `shrug.svg` | |
| `point` | `point.svg` | |
| `think` | `think.svg` | |

`stand.svg` được sao chép nhưng chưa có enum nào trỏ tới.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung `night` (`#0F1B2D`); cột nội dung `x 120–960`, `y 240–1380`; phụ đề `y 1400–1520` để trống; `y 0–240` và `1540–1920` chỉ nền.
- Một thẻ sân khấu `card-strong` (`#1E3350`) viền hairline bo 18 px phủ cả cột nội dung; chỉ dùng màu trong bảng màu `night`.
- Mascot cả người cao 1000 px (phần nét vẽ ≈ 900 px) căn giữa trong thẻ; câu chữ Inter 800, 68 px, căn giữa, ở dưới chân mascot (`y ≈ 1232–1372`), tối đa 2 dòng.
- Frame 0 có mascot (đang vào, scale 0,55) và thẻ; một accent mỗi khung (từ khoá trong câu chữ, hoặc không có).

## Layout 16:9 (YouTube, 1920×1080)
Mascot trái-giữa cao ≥ 800 px, câu chữ lớn bên phải; lề an toàn ≥ 80 px; chữ ≥ 56 px.

## Beats
- 0–0,4 s: mascot bật vào (scale 0,55→1,06→1, trượt lên 90 px, `power2.out`), câu chữ hiện từ 0,12 s.
- 0,5–3 s: chuyển động phụ, mascot nghiêng ±2,5° quanh chân, không đứng yên quá 3 s.

## In/Out motion
GSAP `fromTo` chỉ, không `from`, không shader. Ra: cắt hoặc fade-through ở tầng dựng.

## Default transition
Cắt thẳng vào/ra (cảnh ngắn, nhịp nhanh); không whoosh.

## SFX points
Một `pop` nhẹ ở 0,15 s khi mascot bật vào. Không thêm SFX khác.

## Duration
Mặc định 3 s (khoảng 2–3 s). Không kéo dài hơn.

## beginner vs tech
Giống nhau; L0 dùng câu chữ đời thường, L1–L4 có thể nêu kết quả bất ngờ của code (ví dụ `"Ủa, sao lại ra *3*?"`). Không dùng meme hay ảnh/clip bên thứ ba.

## Source note
Tự dựng HTML + SVG nội tuyến (sao chép từ `brand/mascot/full/`, 5 file, chọn theo pose lúc chạy) + GSAP. Biến thành phần: `react-pose`, `react-caption`. Chữ Việt có dấu mặc định.
