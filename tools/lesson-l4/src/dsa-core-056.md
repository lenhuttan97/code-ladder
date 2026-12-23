title: "Chứng minh tính đúng: vì sao thuật toán này không sai"
+ https://leetcode.com/problems/non-overlapping-intervals/

# Mục tiêu

Sau bài này, người học làm được:

1. Viết bất biến vòng lặp và kiểm tra nó ở ba thời điểm: bắt đầu, sau mỗi bước, kết thúc.
2. Dùng lập luận hoán đổi để chứng minh một thuật toán tham lam.
3. Tìm phản ví dụ nhỏ bằng máy cho một ý tưởng sai.
4. Nói rõ test chứng minh được gì và không chứng minh được gì.

# Giải thích

Bài 042 dặn: tham lam chỉ đúng khi chứng minh được. Bài 012 dặn: cẩn thận biên của binary search. Bài này cho bạn hai công cụ để tự tin ở cả hai chỗ.

## Bất biến vòng lặp

**Bất biến** (invariant) là một câu luôn đúng tại đầu mỗi vòng lặp. Để chứng minh, trả lời ba câu:

1. **Khởi đầu**: trước vòng đầu tiên nó có đúng không?
2. **Duy trì**: đúng trước một vòng thì sau vòng đó còn đúng không?
3. **Kết thúc**: khi vòng lặp dừng, nó cho ta kết quả gì? Và vòng lặp có chắc chắn dừng không?

Cách nghĩ này giống quy nạp: bước đầu đúng, mỗi bước giữ được, nên mọi bước đều đúng.

## Lập luận hoán đổi

Thuật toán tham lam chọn món `g` đầu tiên. Lấy một lời giải tối ưu bất kỳ. Nếu nó không chứa `g`, ta **đổi** một món của nó lấy `g` và chỉ ra lời giải không tệ đi. Vậy luôn có lời giải tối ưu bắt đầu bằng `g`. Lặp lại cho phần còn lại.

## Phản ví dụ rẻ hơn chứng minh

Trước khi chứng minh, hãy thử bác bỏ. Một phản ví dụ là đủ để loại ý tưởng. Máy tìm phản ví dụ nhỏ rất nhanh nếu bạn có bản vét cạn.

# Ví dụ

## Ví dụ mẫu (I Do): binary search với bất biến viết thành code

@@code invariant.py

@@out invariant.py

Bất biến: mọi số bên trái `low` đều nhỏ hơn `target`; mọi số từ `high` trở đi đều lớn hơn hoặc bằng.

1. **Khởi đầu**: `low = 0`, `high = len`. Hai phần đều rỗng nên câu nào cũng đúng.
2. **Duy trì**: nếu `numbers[middle] < target` thì mọi số tới `middle` đều nhỏ hơn (mảng đã sắp), nên đặt `low = middle + 1`. Ngược lại, từ `middle` trở đi đều lớn hơn hoặc bằng, nên đặt `high = middle`.
3. **Kết thúc**: mỗi vòng khoảng `[low, high)` ngắn đi ít nhất 1, vì `low <= middle < high`. Khi `low == high`, vị trí đó ngăn đúng hai phần.

Nhờ bất biến, bạn không phải nhớ khi nào `+1`. Hãy hỏi: gán thế này thì câu bất biến còn đúng không?

Các dòng `assert` duyệt cả mảng nên làm chậm hàm. Chúng để học và để test; bỏ đi khi dùng thật.

## Tham lam: xếp nhiều cuộc họp nhất vào một phòng

Đây là phần lõi của bài **435. Non-overlapping Intervals** (https://leetcode.com/problems/non-overlapping-intervals/). Có ba ý tưởng nghe đều hợp lý: chọn cuộc bắt đầu sớm nhất, ngắn nhất, hoặc kết thúc sớm nhất.

@@code meetings.py

Để máy tìm phản ví dụ:

@@code counterexample.py

@@out counterexample.py

- Bắt đầu sớm nhất: gặp hai cuộc cùng bắt đầu lúc 4, phép sắp có thể chọn cuộc dài tới 10, chặn mất cuộc `(7, 9)`.
- Ngắn nhất: chọn `(4, 9)` ở giữa, chặn cả hai cuộc hai bên.
- Kết thúc sớm nhất: 20 000 lần thử không thấy phản ví dụ. Đây là **dấu hiệu**, chưa phải chứng minh.

Chứng minh bằng hoán đổi:

> Gọi `g` là cuộc kết thúc sớm nhất. Lấy một lịch tối ưu, gọi `f` là cuộc đầu tiên trong lịch đó. Vì `g` kết thúc không muộn hơn `f`, thay `f` bằng `g` thì các cuộc sau vẫn không bị chồng. Số cuộc giữ nguyên, nên lịch mới cũng tối ưu và bắt đầu bằng `g`. Sau `g`, phần còn lại là cùng bài toán với ít cuộc hơn.

Điểm then chốt là chữ "vì": `g` kết thúc sớm nhất nên không cản ai mà `f` không cản. Thử viết câu này cho "ngắn nhất", bạn sẽ thấy nó không đi tiếp được.

## Cùng làm (We Do): chia mảng theo mốc

Hàm đưa các số nhỏ hơn `pivot` lên đầu. Điền bất biến và lý do:

```
for index in range(len(numbers)):
    # Bất biến: numbers[:boundary] gồm các số ____
    #           numbers[boundary:index] gồm các số ____
    if numbers[index] < pivot:
        đổi chỗ numbers[boundary] và numbers[index]; boundary += 1
```

1. Khởi đầu, hai đoạn dài bao nhiêu?
2. Khi `numbers[index] < pivot`, số bị đổi ra vị trí `index` thuộc loại nào? Vì sao nó hợp lệ ở đó?
3. Khi vòng lặp dừng, bất biến nói gì?

Đáp án: nhỏ hơn `pivot`; lớn hơn hoặc bằng `pivot`. (1) Cả hai rỗng. (2) Đó là số đầu tiên của đoạn "lớn hơn hoặc bằng", nên chuyển nó về cuối đoạn vẫn đúng. (3) Cả mảng được chia thành hai đoạn đúng yêu cầu.

@@func solutions.py partition

## Tự làm (You Do)

1. Có n việc chạy lần lượt trên một máy. Sắp thế nào để tổng thời gian chờ nhỏ nhất? Chứng minh bằng cách đổi chỗ hai việc kề nhau.
2. Viết bất biến cho insertion sort. Chỉ nói "phần đầu đã sắp" có đủ không?
3. Chứng minh thuật toán Kruskal: cạnh nhẹ nhất nối hai thành phần luôn nằm trong một cây khung nhỏ nhất nào đó. Gợi ý: thêm cạnh vào cây tối ưu thì tạo ra vòng, bỏ cạnh nào?

@@func solutions.py total_wait,best_order,insertion_sort

Lời giải:

1. Việc ngắn trước. Nếu việc dài `x` đứng ngay trước việc ngắn `y`, đổi chỗ thì `y` bớt chờ `x`, còn `x` chờ thêm `y`. Tổng giảm `x − y > 0`. Các việc khác không đổi. Vậy lịch tối ưu không có cặp nào ngược thứ tự.
2. Không đủ. Một hàm trả về toàn số 0 cũng "đã sắp". Phải thêm: phần đầu chứa **đúng** các số đã xét.
3. Vòng vừa tạo có một cạnh khác cũng nối hai thành phần đó, và nó nặng ít nhất bằng cạnh nhẹ nhất. Bỏ nó đi, tổng không tăng.

# Khác ở Java và Node.js

**Java**: câu `assert` có sẵn trong ngôn ngữ nhưng mặc định **bị tắt**; chạy với `java -ea` để bật. Đừng đặt việc cần thiết trong `assert`. Ngoài ra `(low + high) / 2` có thể tràn `int` với mảng rất lớn, nên viết `low + (high - low) / 2`.

**Node.js**: dùng `import assert from 'node:assert/strict'`, luôn chạy. `Math.floor((low + high) / 2)` là bắt buộc vì phép chia cho số thực.

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Sửa biên theo cảm giác** (`off_by_one`): `high = middle - 1` bỏ qua chính `middle`, trong khi `middle` có thể là đáp án. Bất biến "từ `high` trở đi đều lớn hơn hoặc bằng" chỉ cho phép `high = middle`.
2. **"Tham lam đúng với tiền thật nên đúng với mọi loại tiền"** (`coins_greedy`): với đồng 1, 3, 4 thì số 6 bị chia thành 4+1+1. Lập luận hoán đổi hỏng ở chỗ: đổi 3+3 lấy 4 thì phần còn lại tốn nhiều đồng hơn. Dùng quy hoạch động.
3. **"Qua 1000 test ngẫu nhiên là đã chứng minh"**: test chỉ xét các trường hợp đã thử. Nó bác bỏ rất tốt, và không khẳng định được cho mọi đầu vào.
4. **Quên chứng minh vòng lặp dừng**: với `low = middle`, khi `high = low + 1` thì `middle == low` và vòng lặp đứng yên mãi mãi.

# Tóm tắt

- Bất biến: đúng lúc đầu, được giữ qua mỗi vòng, và cho kết quả lúc dừng.
- Luôn kiểm tra riêng rằng vòng lặp sẽ dừng.
- Hoán đổi: biến lời giải tối ưu bất kỳ thành lời giải bắt đầu giống tham lam mà không tệ đi.
- Tìm phản ví dụ nhỏ trước, chứng minh sau.

Bài tiếp theo: `057-dp-design-trade-offs`, cùng một công thức quy hoạch động, viết cách nào?
=====QUIZ
# Quiz: Chứng minh tính đúng

Trả lời mà không mở lại bài.

1. Ba câu hỏi khi chứng minh bằng bất biến vòng lặp là gì?
2. Viết bất biến cho vòng lặp tìm số lớn nhất: `best = a[0]; for x in a[1:]: best = max(best, x)`.
3. Trong `lower_bound`, vì sao gán `high = middle` mà không phải `middle - 1`?
4. Vòng lặp `while low < high` với `low = middle` (làm tròn xuống) có thể mắc lỗi gì? Cho ví dụ `low`, `high` cụ thể.
5. Kể lại lập luận hoán đổi cho bài xếp cuộc họp bằng 2–3 câu.
6. Tìm phản ví dụ gồm ba cuộc họp cho cách "chọn cuộc ngắn nhất trước".
7. Một hàm sắp xếp chỉ được test bằng "kết quả tăng dần". Hàm sai nào vẫn qua được?
8. Bạn chạy 20 000 trường hợp ngẫu nhiên, không có phản ví dụ. Được kết luận gì?

<details><summary>Đáp án gợi ý</summary>

1. Đúng trước vòng đầu? Mỗi vòng có giữ được không? Khi dừng nó cho kết quả gì (và có chắc dừng không)?
2. Trước mỗi vòng, `best` là số lớn nhất trong các số đã xét.
3. `middle` có thể chính là đáp án. Bất biến chỉ nói từ `middle` trở đi đều lớn hơn hoặc bằng `target`.
4. Lặp vô hạn: `low = 3`, `high = 4` thì `middle = 3`, `low` không đổi.
5. Lấy lịch tối ưu bất kỳ, thay cuộc đầu tiên bằng cuộc kết thúc sớm nhất. Cuộc này kết thúc không muộn hơn nên không chồng lên các cuộc sau, số cuộc giữ nguyên. Lặp lại cho phần còn lại.
6. Ví dụ `(1, 5)`, `(4, 7)`, `(6, 10)`: cuộc ngắn nhất ở giữa chặn hai cuộc kia.
7. Hàm trả về danh sách rỗng hoặc toàn số 0. Phải kiểm tra thêm rằng các phần tử giữ nguyên.
8. Chưa có bằng chứng là sai trong phạm vi đã thử. Không kết luận được là đúng với mọi đầu vào.

</details>
