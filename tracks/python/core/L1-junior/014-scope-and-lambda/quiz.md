# Quiz: Phạm vi biến, closure và lambda

1. Kể theo thứ tự bốn nơi Python tìm khi gặp một tên biến trong hàm.
2. Vì sao hai hàm khác nhau cùng dùng biến `total` mà không ảnh hưởng nhau?
3. **Đoán output.**
   ```python
   x = 1


   def f():
       x = 2
       print(x)


   f()
   print(x)
   ```
4. **Đoán output.**
   ```python
   def make_adder(n):
       def add(value):
           return value + n

       return add


   add_two = make_adder(2)
   add_ten = make_adder(10)
   print(add_two(5))
   print(add_ten(5))
   ```
5. Viết lại hàm sau bằng `lambda` để đưa thẳng vào `apply_twice(..., 4)`:
   ```python
   def half(n):
       return n / 2
   ```
6. `button_action = save` khác `button_action = save()` thế nào, biết `save` là
   một hàm?
7. **Tìm lỗi.** Đoạn dưới báo lỗi gì? Sửa mà không dùng `global`.
   ```python
   count = 5


   def increase():
       count = count + 1


   increase()
   print(count)
   ```
8. Một bạn nói: "Hàm chỉ đọc biến toàn cục thì cũng bị `UnboundLocalError`."
   Đúng hay sai? Vì sao?
9. **Tìm lỗi.** `lambda n: return n * 2` sai ở đâu?
10. Bạn cần ba hàm tính thuế với mức 5, 8 và 10 phần trăm. Viết một hàm tạo ra
    cả ba.

<details>
<summary>Đáp án gợi ý</summary>

1. Hàm hiện tại, hàm bao ngoài, mức file (toàn cục), các tên có sẵn.
2. Mỗi `total` là biến cục bộ của hàm chứa nó, chỉ tồn tại khi hàm đó chạy.
3. `2` rồi `1`. Phép gán trong `f` tạo biến cục bộ. Đáp án sai thường gặp: `2`
   rồi `2`.
4. `7` rồi `15`. Mỗi hàm nhớ `n` của riêng nó.
5. `apply_twice(lambda n: n / 2, 4)`, cho `1.0`.
6. `save` gán bản thân hàm, để dành gọi sau. `save()` chạy hàm ngay và gán kết
   quả trả về.
7. `UnboundLocalError: cannot access local variable 'count' where it is not
   associated with a value`. Sửa:
   ```python
   def increase(count):
       return count + 1


   count = increase(5)
   print(count)
   ```
   In `6`.
8. Sai. Chỉ đọc thì Python tìm ra biến toàn cục bình thường. Lỗi xuất hiện khi
   trong hàm có phép gán vào tên đó, vì tên trở thành cục bộ trong cả hàm.
9. Sau dấu `:` của `lambda` chỉ được có một biểu thức, `return` là câu lệnh nên
   báo `SyntaxError`. Sửa: `lambda n: n * 2`.
10. ```python
    def make_tax(percent):
        def tax(price):
            return price * percent // 100

        return tax


    tax_5 = make_tax(5)
    tax_8 = make_tax(8)
    tax_10 = make_tax(10)
    ```
    Lỗi thường gặp: viết `return tax()` hoặc `return tax(price)`, tức là gọi hàm
    thay vì trả về hàm.

</details>
