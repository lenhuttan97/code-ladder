---
title: "Mini-project: thu nhỏ ảnh hàng loạt, đo và giải thích"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L3-senior/054-threading
  - tracks/python/core/L3-senior/055-multiprocessing
  - tracks/python/core/L3-senior/056-concurrent-futures
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/concurrent.futures.html
  - https://netpbm.sourceforge.net/doc/ppm.html
  - https://docs.python.org/3/library/os.html#os.replace
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một project thành phần tính toán, phần điều phối và dòng lệnh.
2. Xử lý một file hỏng mà không làm hỏng cả lô.
3. Đo tăng tốc với nhiều số tiến trình và giải thích vì sao không tăng mãi.
4. Bảo đảm file kết quả không bao giờ dở dang.

# Giải thích

Project này ghép bài 054 tới 056: đọc mọi ảnh trong thư mục, thu nhỏ một nửa, ghi sang thư mục khác.

## Vì sao tự viết phần xử lý ảnh?

Ta dùng định dạng **PPM**: vài chữ ở đầu file, sau đó là ba byte (đỏ, lục, lam) cho mỗi điểm ảnh. Nhờ vậy không cần thư viện, và phép tính là Python thuần, đúng loại việc bị GIL chặn. Trong việc thật, hãy dùng Pillow: phần
nặng của nó viết bằng C, nhanh hơn nhiều, và có thể khiến thread cũng có ích. Phải đo mới biết.

## Ba quyết định thiết kế

1. **Gửi đường dẫn, không gửi ảnh.** Tiến trình con tự đọc và ghi, nên không có điểm ảnh nào qua ranh giới tiến trình.
2. **Ghi ra file tạm rồi đổi tên.** Mất điện giữa chừng thì chỉ còn file `.part`, không có ảnh hỏng mang tên thật.
3. **Pool được truyền vào.** Test chạy bằng thread cho nhanh, chương trình chạy bằng tiến trình.

## Giới hạn của tăng tốc

Nếu 90% công việc chia được và 10% phải làm tuần tự, thì dù có vô số nhân, tổng thời gian không thể dưới 10%. Đây là **định luật Amdahl** (`amdahl.py`):

```python
def best_speedup(parallel_share, workers):
    """Amdahl's law: the part that cannot be split sets the limit."""
    return 1 / ((1 - parallel_share) + parallel_share / workers)


for workers in (2, 4, 8, 1000):
    print(f"{workers:>4} workers: x{best_speedup(0.9, workers):.1f}")
```

```
   2 workers: x1.8
   4 workers: x3.1
   8 workers: x4.7
1000 workers: x9.9
```

# Ví dụ

## Ví dụ mẫu (I Do)

### Phần tính toán: `images.py`

```python
"""Tiny image tools for the binary PPM format (P6, 3 bytes per pixel)."""
from pathlib import Path


def read_ppm(path):
    data = Path(path).read_bytes()
    parts = data.split(maxsplit=4)
    if len(parts) < 4 or parts[0] != b"P6" or parts[3] != b"255":
        raise ValueError(f"{Path(path).name} is not a supported PPM file")
    width, height = int(parts[1]), int(parts[2])
    pixels = data[len(data) - width * height * 3:]
    if len(data) < width * height * 3 or len(pixels) != width * height * 3:
        raise ValueError(f"{Path(path).name} is truncated")
    return width, height, pixels


def write_ppm(path, width, height, pixels):
    Path(path).write_bytes(b"P6\n%d %d\n255\n" % (width, height) + bytes(pixels))


def half_size(width, height, pixels):
    """Every new pixel is the average of a 2 x 2 block."""
    new_width, new_height = width // 2, height // 2
    result = bytearray(new_width * new_height * 3)
    position = 0
    row_bytes = width * 3
    for y in range(new_height):
        top = 2 * y * row_bytes
        for x in range(new_width):
            a = top + 6 * x
            b = a + row_bytes
            for channel in range(3):
                result[position] = (pixels[a + channel] + pixels[a + channel + 3]
                                    + pixels[b + channel] + pixels[b + channel + 3]) // 4
                position += 1
    return new_width, new_height, result
```

`half_size` lấy trung bình mỗi khối 2 × 2. Cạnh lẻ thì bỏ hàng hoặc cột cuối.

`read_ppm` lấy điểm ảnh bằng cách đếm từ **cuối** file. Tách theo khoảng trắng thì sai, vì byte điểm ảnh đầu tiên có thể trùng mã của dấu cách.

### Phần điều phối: `resize_folder.py`

```python
"""Halve every .ppm file of a folder with a process pool."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from images import half_size, read_ppm, write_ppm


def resize_one(source, target):
    """Runs in a worker: read, resize and write, so that no pixel crosses a process border."""
    temporary = Path(target).with_suffix(".part")
    write_ppm(temporary, *half_size(*read_ppm(source)))
    os.replace(temporary, target)


def resize_folder(source_folder, target_folder, pool):
    """Return (names done, {name: error}). One bad file does not stop the others."""
    target_folder = Path(target_folder)
    target_folder.mkdir(parents=True, exist_ok=True)
    futures = {
        pool.submit(resize_one, path, target_folder / path.name): path.name
        for path in sorted(Path(source_folder).glob("*.ppm"))
    }
    done, errors = [], {}
    for future in as_completed(futures):
        if error := future.exception():
            errors[futures[future]] = error
        else:
            done.append(futures[future])
    return sorted(done), errors


def main():
    source_folder, target_folder = sys.argv[1:]
    with ProcessPoolExecutor() as pool:
        done, errors = resize_folder(source_folder, target_folder, pool)
    print(f"resized {len(done)} files")
    for name, error in sorted(errors.items()):
        print(f"skipped {name}: {error}")
    return 1 if errors else 0


if __name__ == "__main__" and len(sys.argv) == 3:
    sys.exit(main())
```

- `os.replace` đổi tên trong một bước, và ghi đè được file cũ. Chạy lại chương trình vẫn an toàn.
- `errors` giữ lỗi theo tên file. Mã thoát 1 báo cho script gọi nó biết có file chưa xong.

`demo.sh` tạo 6 ảnh bằng `sample_images.py`, thêm một file hỏng, rồi chạy:

```bash
folder="$(mktemp -d)"
trap 'rm -rf "$folder"' EXIT
python3 -c "from sample_images import make_samples; make_samples('$folder', 6, 64)"
echo "not an image" > "$folder/broken.ppm"
python3 resize_folder.py "$folder" "$folder/small"
echo "exit code $?"
ls "$folder/small" | wc -l
```

```
resized 6 files
skipped broken.ppm: broken.ppm is not a supported PPM file
exit code 1
6
```

### Đo

`measure_speed.py` xử lý 24 ảnh 500 × 500. Một lần chạy trên máy viết bài:

```
24 images, 16 logical CPUs
ProcessPoolExecutor  1 workers  0.59s  x1.0
ThreadPoolExecutor   4 workers  0.59s  x1.0
ProcessPoolExecutor  2 workers  0.29s  x2.0
ProcessPoolExecutor  4 workers  0.15s  x3.9
ProcessPoolExecutor  8 workers  0.11s  x5.6
```

Đọc bảng:

- 4 thread gần như bằng 1 tiến trình: phép tính là Python thuần, GIL chặn.
- 2 tiến trình nhanh khoảng gấp đôi.
- 8 tiến trình không đạt gấp 8. Có phí khởi động tiến trình, phần tuần tự, và các nhân dùng chung bộ nhớ, đĩa.

Đo lại vài lần trước khi kết luận: máy đang bận việc khác thì số sẽ lệch.

## Cùng làm (We Do): ghi file an toàn

Điền chỗ trống để file đích hoặc là bản cũ, hoặc là bản mới hoàn chỉnh:

```python
def resize_one(source, target):
    temporary = Path(target).with_suffix("____")
    write_ppm(____, *half_size(*read_ppm(source)))
    os.____(temporary, target)
```

Gợi ý: nếu `write_ppm` dừng giữa chừng thì file nào bị dở? File tạm nên nằm cùng thư mục với file đích, vì sao?

Đáp án là hàm `resize_one` ở trên. File tạm cùng thư mục thì chắc chắn cùng ổ đĩa; đổi tên qua ổ đĩa khác sẽ báo lỗi.

## Tự làm (You Do)

1. Thêm tùy chọn bỏ qua ảnh đã có kết quả **mới hơn** ảnh gốc. So `st_mtime` của hai file.
2. In tiến độ `12/24` sau mỗi ảnh xong. Đặt dòng in ở tiến trình nào?
3. Thêm `max_workers` lấy từ biến môi trường như bài 053. Đo với 1, 4, 16 rồi vẽ lại bảng cho máy của bạn.
4. Đổi `half_size` sang Pillow và đo lại bằng thread. Giải thích con số mới.

Gợi ý kiểm tra: bài 1 đúng khi chạy lần hai in `resized 0 files`. Bài 2 in ở tiến trình **chính**, trong vòng `as_completed`; in từ tiến trình con thì các dòng xen lẫn nhau.

`test_resize.py` có sẵn test cho phần gốc: màu trung bình, cạnh lẻ, file cụt, và kết quả giống nhau giữa thread với tiến trình. Thêm test cho phần bạn viết.

# Lỗi hay gặp

## 1. Trả ảnh về tiến trình chính để ghi

Ảnh 500 × 500 là 750 000 byte. Gửi kết quả về rồi mới ghi thì tiến trình chính thành nút cổ chai, và mỗi ảnh bị pickle thêm một lần.

Sửa: làm trọn đọc, tính, ghi trong tiến trình con.

## 2. Kết luận từ một ảnh nhỏ

Với 1 ảnh 10 × 10, tiến trình **chậm hơn** chạy tuần tự, vì phí khởi động lớn hơn phép tính.

Sửa: đo với dữ liệu cỡ thật. Ghi kèm số nhân, số file và kích thước.

## 3. Đặt số tiến trình thật lớn

Việc nặng CPU không nhanh thêm khi số tiến trình vượt số nhân, mà còn tốn thêm bộ nhớ.

Sửa: để mặc định, hoặc đo rồi chọn.

# Tóm tắt

- Tách tính toán, điều phối và dòng lệnh để test được từng phần.
- Gửi đường dẫn, để tiến trình con làm trọn việc của một file.
- Ghi file tạm rồi `os.replace`.
- File hỏng được ghi nhận, không dừng cả lô.
- Tăng tốc bị giới hạn bởi phần tuần tự; luôn đo trên dữ liệu thật.

Bài tiếp theo: `058-data-pipeline`, đưa dữ liệu bẩn từ file vào cơ sở dữ liệu.
