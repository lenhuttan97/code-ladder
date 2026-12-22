# Quiz: Debug có hệ thống

1. Kể năm bước debug. Bỏ bước đầu tiên thì gặp khó khăn gì?
2. Đọc traceback bắt đầu từ đâu? Dòng dưới cùng cho biết điều gì?
3. Dòng dưới cùng của traceback nằm trong thư viện `json`. Có nên kết luận thư
   viện bị lỗi không? Bạn xem dòng nào tiếp theo?
4. Trong pdb, dòng có `->` đã chạy hay chưa?
5. Phân biệt `n`, `s` và `c`.
6. **Đoán output.**
   ```python
   price = "5"
   print(f"{price=}")
   print(price * 3)
   ```
7. **Tìm lỗi.** Hàm phải trả về trung bình của `[2, 4]` là 3 nhưng ra 2. Bạn đặt
   `breakpoint()` ở đâu và xem gì? Lỗi là gì?
   ```python
   def average(numbers):
       total = 0
       for number in numbers:
           total = number
       return total / len(numbers)
   ```
8. Một bạn bọc cả chương trình trong `try: ... except Exception: pass` và nói đã
   sửa xong. Vì sao đó không phải là sửa?
9. Vì sao số trong `assert average(...) == 9200` phải được tính tay?
10. Chương trình lỗi với file 10000 dòng. Mô tả cách thu nhỏ dữ liệu.

<details>
<summary>Đáp án gợi ý</summary>

1. Lặp lại được, thu nhỏ, đoán và kiểm tra, sửa nguyên nhân, chạy lại. Không lặp
   lại được thì không biết bản sửa có tác dụng hay lỗi chỉ tạm vắng mặt.
2. Từ dưới lên. Dòng dưới cùng là loại lỗi và lý do.
3. Thường là không. Đi lên tới dòng đầu tiên thuộc file của mình, xem đã đưa giá
   trị nào vào thư viện.
4. Chưa. Đó là dòng sắp chạy. Đáp án sai thường gặp: vừa chạy xong.
5. `n` chạy hết dòng hiện tại; `s` đi vào hàm được gọi ở dòng đó; `c` chạy tới
   điểm dừng kế tiếp.
6. `price='5'` rồi `555`.
7. Đặt trong vòng lặp sau dòng gán, xem `total` qua từng lượt: 2 rồi 4, không
   cộng dồn. Sửa: `total = total + number`.
8. Lỗi vẫn còn, chỉ bị giấu; chương trình cho kết quả sai hoặc dừng nửa chừng mà
   không ai biết.
9. Nếu chép từ kết quả chương trình thì khi chương trình sai, `assert` vẫn đúng.
10. Chia đôi: chạy nửa đầu; còn lỗi thì giữ nửa đó, không thì lấy nửa kia; lặp lại
    tới khi còn một hai dòng.

</details>
