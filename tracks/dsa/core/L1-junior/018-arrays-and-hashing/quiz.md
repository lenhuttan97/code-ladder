# Quiz: Mảng và băm

1. Đề bài có những dấu hiệu nào thì nên nghĩ tới bảng băm?
2. Cách vét cạn của Two Sum tốn bao nhiêu bước với mảng `n` phần tử? Cách dùng
   `dict` tốn bao nhiêu thời gian và bộ nhớ?
3. Ta đổi cái gì lấy cái gì khi dùng bảng băm?
4. Trong Two Sum, vì sao phải tra bảng **trước** khi ghi `nums[i]` vào bảng?
   Cho một ví dụ cho kết quả sai nếu làm ngược lại.
5. Valid Anagram: vì sao bảng đếm 26 ô đủ dùng ở bài này? Khi nào phải dùng
   `dict`/`Counter` không giới hạn khóa?
6. Contains Duplicate có thể giải mà không dùng thêm bộ nhớ theo `n` không? Độ
   phức tạp khi đó là bao nhiêu?
7. Đoạn Python `if index_by_value.get(target - n):` sai ở đâu?
8. "Bảng băm tra cứu O(1)" đúng trong trường hợp nào, sai trong trường hợp nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Đề hỏi một phần tử đã xuất hiện chưa, xuất hiện mấy lần, hoặc phần còn thiếu
   (`target - x`) có trong mảng không.
2. Vét cạn khoảng `n²` bước (O(n²)). Dùng `dict`: O(n) thời gian, O(n) bộ nhớ.
3. Đổi bộ nhớ (O(n) cho bảng) lấy thời gian (từ O(n²) xuống O(n)).
4. Để một phần tử không tự ghép với chính nó. Ví dụ `[3, 2, 4]`, `target = 6`:
   ghi 3 trước rồi tra `6 - 3 = 3` sẽ trả `[0, 0]`, trong khi đáp án đúng là `[1, 2]`.
5. Chỉ có 26 chữ thường, nên bảng đếm có tối đa 26 ô: bộ nhớ O(1). Khi đầu vào có
   thể chứa ký tự bất kỳ (Unicode) thì số khóa không giới hạn, dùng `dict`/`Counter`.
6. Có: sắp xếp rồi so hai phần tử kề nhau. O(n log n) thời gian. Bộ nhớ thêm nhỏ
   (O(log n) tới O(n) tùy hàm sort của ngôn ngữ), và làm thay đổi mảng đầu vào.
7. Vị trí `0` là falsy, nên cặp có phần tử đầu mảng bị bỏ qua. Phải viết
   `if j is not None`.
8. Đúng ở trường hợp trung bình, khi hàm băm phân tán đều. Trường hợp xấu nhất
   nhiều khóa va chạm vào cùng một ô, tra cứu chậm hơn nhiều.

</details>
