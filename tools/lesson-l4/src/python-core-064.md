title: "Case study: tối ưu một chương trình chậm, có bằng chứng"
+ https://docs.python.org/3/library/profile.html
+ https://docs.python.org/3/library/functools.html#functools.lru_cache

# Mục tiêu

Sau bài này, người học làm được:

1. Theo quy trình đo, tìm, sửa một chỗ, đo lại.
2. Giữ kết quả đúng nhờ test so với bản cũ.
3. Tính trước lợi ích tối đa của một thay đổi.
4. Quyết định lúc nào nên dừng.

# Giải thích

Bài 063 cho bạn công cụ. Bài này dùng chúng trên một chương trình từ đầu tới cuối: đọc log truy cập, đếm người dùng, và với mỗi trang thì đếm lượt cùng thời gian chậm nhất.

## Quy trình

1. **Đặt mục tiêu**: "20 000 dòng dưới 50 ms". Không có mục tiêu thì không biết lúc nào dừng.
2. **Giữ bản cũ làm chuẩn**: mọi bản mới phải cho cùng kết quả.
3. **Profile** để tìm chỗ tốn nhất.
4. **Sửa đúng một chỗ**, đo lại, ghi số.
5. Lặp lại tới khi đạt mục tiêu.

Sửa ba chỗ cùng lúc thì không biết chỗ nào có tác dụng, và khi hỏng cũng không biết do đâu.

## Tính trước lợi ích

Nếu một phần chiếm tỷ lệ `p` thời gian và bạn làm nó nhanh gấp `k` lần, cả chương trình nhanh gấp `1 / ((1 − p) + p / k)`. Đây là **định luật Amdahl** (`amdahl.py`):

@@func amdahl.py overall_speedup

@@out amdahl.py

Tăng 100 lần ở phần 5% chỉ được 1,05 lần. Hãy tính trước khi bắt tay vào.

# Ví dụ

## Ví dụ mẫu (I Do): từ 188 ms xuống 5 ms

Bản đầu, đúng và chậm:

@@code slow_log.py

**Vòng 1.** `python profile_steps.py slow` với 10 000 dòng:

```
   ncalls  tottime  cumtime  filename:lineno(function)
        1    0.176    0.199  slow_log.py:10(summarize)
    10000    0.004    0.022  slow_log.py:5(parse)
```

`summarize` tự tốn 0,176 trên 0,199 giây, còn `parse` chỉ 0,022. `cProfile` không chỉ ra dòng nào bên trong, nên phải đọc code. Có hai nghi phạm: `not in users` trên list, và vòng lặp duyệt lại mọi hàng cho từng trang. Sửa cái đầu trước, vì chỉ cần một dòng:

@@func steps.py with_user_set

**Vòng 2.** Profile lại: thời gian riêng còn 0,065 trên 0,092 giây, vẫn cao nhất. Giờ chỉ còn nghi phạm thứ hai: 150 trang nhân 10 000 hàng là 1,5 triệu lần so sánh. Gom theo trang trong một lượt:

@@func steps.py with_one_pass

**Vòng 3.** Bức tranh đổi hẳn:

```
        1    0.012    0.042  steps.py:16(with_one_pass)
    10000    0.005    0.025  slow_log.py:5(parse)
```

Giờ `parse` chiếm hơn nửa. Định dạng dòng cố định, phân cách bằng dấu cách, nên `split` đủ thay biểu thức chính quy:

@@func steps.py with_split

**Kết quả đo ngoài** (`measure.py`, 10 000 dòng, tốt nhất trong ba lần):

```
  summarize         188 ms    1.0x
  with_user_set      70 ms    2.6x
  with_one_pass      19 ms    9.9x
  with_split          5 ms   35.4x
```

Hai điều đáng nhớ:

- Ở vòng 1, `parse` chỉ chiếm khoảng một phần mười. Tối ưu nó lúc đó gần như vô ích; tới vòng 3 nó mới đáng làm.
- Bước 3 có giá: `split` không còn kiểm tra định dạng chặt như biểu thức chính quy. Nếu mục tiêu đã đạt ở bước 2, dừng ở bước 2 là lựa chọn tốt hơn.

## Test giữ cho kết quả đúng

`test_versions.py` so mọi bản với bản đầu trên dữ liệu ngẫu nhiên:

```python
    def test_every_version_gives_the_same_answer(self):
        for seed in range(5):
            lines = make_lines(400, seed)
            for function in (with_user_set, with_one_pass, with_split):
                self.assertEqual(function(lines), summarize(lines))
```

Viết test này **trước** khi sửa dòng đầu tiên.

## Cùng làm (We Do): chọn việc đáng làm

Một báo cáo chạy 60 giây. Profile cho thấy: đọc cơ sở dữ liệu 45 s, tính toán 12 s, ghi file 3 s.

```
Ghi file nhanh gấp 10:           còn ____ s
Tính toán nhanh gấp 4:           còn ____ s
Đọc cơ sở dữ liệu nhanh gấp 5:   còn ____ s
Muốn dưới 20 s, bắt buộc phải sửa phần nào? ____
```

Đáp án: 57,3; 51; 24; phải sửa phần cơ sở dữ liệu, vì bỏ hẳn hai phần kia vẫn còn 45 giây. Riêng nó chưa đủ: còn 24 giây, cần thêm phần tính toán để xuống 15.

## Tự làm (You Do)

1. Đặt mục tiêu cho `common_words_slow` dưới đây với 2000 câu, rồi tìm hai chỗ chậm bằng profile.
2. Viết `common_words` cho cùng kết quả, có test so hai bản.
3. Áp dụng quy trình cho một script của bạn. Ghi bảng: thay đổi, thời gian trước, thời gian sau, giữ hay bỏ.

@@code you_do.py

@@out you_do.py

`words = words + ...` chép lại cả list mỗi vòng. `words.count(word)` duyệt toàn bộ cho từng từ.

# Lỗi hay gặp

## 1. Thêm cache mà quên dữ liệu có thể đổi

@@code misconception_cache.py

@@out misconception_cache.py

Vì sao: `@cache` nhớ kết quả theo tham số, không biết `PRICES` đã đổi. Chương trình nhanh hơn và sai. Sửa: chỉ cache hàm có kết quả phụ thuộc duy nhất vào tham số, hoặc xóa cache khi dữ liệu đổi.

## 2. Tối ưu chỗ "trông xấu"

Biểu thức chính quy trông đắt nên hay bị sửa đầu tiên. Ở vòng 1 nó chiếm khoảng 10%. Sửa: theo profile, không theo cảm giác.

## 3. Báo "nhanh gấp 35 lần" mà không ghi điều kiện

Tỷ lệ này đúng với 10 000 dòng, 150 trang, 2500 người dùng. Dữ liệu khác thì tỷ lệ khác. Sửa: ghi kích thước dữ liệu, phiên bản Python, cách đo.

## 4. Không dừng lại

Từ 5 ms xuống 4 ms đổi bằng code khó đọc thì người dùng không thấy khác. Sửa: đạt mục tiêu thì dừng, ghi lại ý tưởng còn lại.

# Tóm tắt

- Mục tiêu, bản chuẩn, profile, sửa một chỗ, đo lại.
- Sau mỗi lần sửa, chỗ chậm nhất có thể chuyển sang nơi khác: profile lại.
- Tính lợi ích tối đa trước khi làm.
- Test so với bản cũ giữ kết quả đúng.
- Đạt mục tiêu thì dừng.

Bài tiếp theo: `065-project-speed-up`, áp dụng quy trình cho pipeline dữ liệu.
=====QUIZ
# Quiz: Tối ưu có bằng chứng

Trả lời mà không mở lại bài.

1. Kể năm bước của quy trình tối ưu.
2. Vì sao chỉ sửa một chỗ mỗi vòng?
3. Một phần chiếm 40% thời gian. Dù làm nó nhanh vô hạn, chương trình nhanh tối đa gấp mấy?
4. Vòng 1, `parse` chiếm 10%. Vòng 3 nó chiếm hơn nửa dù không ai sửa nó. Giải thích.
5. Tìm chỗ chậm: `result = result + [x]` trong vòng lặp n lần. Độ phức tạp là gì? Sửa thế nào?
6. Khi nào thêm `@cache` làm chương trình sai?
7. Bản mới nhanh gấp 20 lần. Bạn cần gì nữa trước khi thay bản cũ?
8. Mục tiêu 50 ms, đang ở 19 ms, còn ý tưởng xuống 5 ms nhưng code kém chặt hơn. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Đặt mục tiêu, giữ bản cũ làm chuẩn, profile, sửa một chỗ rồi đo, lặp lại tới khi đạt.
2. Để biết thay đổi nào có tác dụng và thay đổi nào gây lỗi.
3. 1 ÷ 0,6 ≈ 1,67 lần.
4. Các phần khác đã nhanh lên nên tổng nhỏ đi, tỷ lệ của `parse` tăng dù thời gian của nó giữ nguyên.
5. O(n²), vì mỗi vòng chép cả list. Dùng `append` hoặc `extend`.
6. Khi kết quả phụ thuộc vào thứ khác ngoài tham số: biến toàn cục, thời gian, cơ sở dữ liệu.
7. Test chứng minh kết quả giống bản cũ trên nhiều dữ liệu, và số đo với dữ liệu cỡ thật.
8. Dừng. Mục tiêu đã đạt; ghi ý tưởng lại cho lúc cần.

</details>
