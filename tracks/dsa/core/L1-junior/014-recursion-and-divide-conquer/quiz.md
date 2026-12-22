# Quiz: Đệ quy và chia để trị

1. Ba câu hỏi trước khi viết hàm đệ quy là gì?
2. "Tin lời gọi nhỏ" nghĩa là gì? Vì sao không nên lần theo mọi lời gọi?
3. Vẽ cây đệ quy của `max_by_halves` với 4 phần tử. Có mấy nút, sâu mấy tầng?
4. Đệ quy từng phần tử và chia đôi: thời gian và bộ nhớ stack của mỗi cách?
5. Tính `power(2, 13)` theo cách chia đôi: các số mũ được gọi lần lượt là gì?
6. **Đoán output.**
   ```python
   def f(n):
       if n == 0:
           return
       f(n - 1)
       print(n, end=" ")
   f(3)
   ```
   Đổi chỗ hai dòng cuối trong hàm thì sao?
7. **Tìm lỗi.** `power(b, e // 2) * power(b, e // 2)` cho kết quả đúng nhưng chậm. Vì sao?
8. **Tìm lỗi.** Hàm trả về `None` với đầu vào lớn nhưng đúng với đầu vào nhỏ. Bạn tìm gì trước?
9. Bài nào hợp chia để trị: (a) tổng một mảng; (b) số Fibonacci thứ n; (c) sắp xếp?
10. Khi nào nên đổi đệ quy thành vòng lặp?

<details>
<summary>Đáp án gợi ý</summary>

1. Trường hợp cơ sở; bài toán nhỏ hơn; cách ghép.
2. Coi như lời gọi trả về đúng điều hàm hứa, chỉ kiểm tra phần ghép. Lần theo hết thì quá nhiều thứ phải nhớ, và không giúp kiểm tra tính đúng.
3. 7 nút, 3 tầng.
4. Đều O(n) thời gian; stack O(n) so với O(log n).
5. 13, 6, 3, 1, 0.
6. `1 2 3`: in sau khi lời gọi nhỏ xong. Đổi chỗ thì `3 2 1`.
7. Hai lời gọi giống nhau tính lại từ đầu, tổng số lời gọi thành O(n).
8. Nhánh gọi đệ quy thiếu `return`.
9. (a) và (c). (b) các phần bị trùng nhau, dùng quy hoạch động.
10. Khi độ sâu tỉ lệ với n và n lớn, nhất là khi lời gọi đệ quy là việc cuối cùng của hàm.

</details>
