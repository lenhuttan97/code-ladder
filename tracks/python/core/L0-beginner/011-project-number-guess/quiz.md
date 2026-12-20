# Quiz: Trò chơi đoán số

1. `import random` dùng để làm gì? Nêu hai hàm của `random` mà bài đã dùng và
   tác dụng của chúng.
2. `random.randint(1, 100)` có thể trả về 1 và 100 không? Vì sao? `randint(10,
   5)` báo lỗi gì?
3. `random.seed(2026)` có tác dụng gì? Vì sao bài dùng seed cố định và khi
   chơi thật nên làm gì với dòng này?
4. Vì sao phải viết `int(input(...))` thay vì chỉ `input(...)` khi so sánh với
   `secret`? Nếu quên thì báo lỗi gì?
5. Trong trò chơi, vì sao cần `break` ở nhánh đoán đúng? Điều gì xảy ra nếu
   quên?
6. Vì sao tạo `guesses = []` trước vòng lặp và gọi `append` mỗi lần đoán? Làm
   sao đếm số lần đoán từ list này?
7. **Đoán output.** Với `random.seed(2026)` và `secret =
   random.randint(1, 100)`, người chơi gõ `50`, `10`, `16`:
   ```python
   guesses = []
   while True:
       guess = int(input("Bạn đoán (1-100): "))
       guesses.append(guess)
       if guess < secret:
           print("Số bí mật lớn hơn")
       elif guess > secret:
           print("Số bí mật nhỏ hơn")
       else:
           print(f"Đúng rồi! Bạn đoán đúng sau {len(guesses)} lần.")
           break
   print("Các lần đã đoán:", guesses)
   ```
   Màn hình in những thông báo nào?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   random.seed(2026)
   secret = random.randint(1, 100)
   ```
   Python báo gì? Vì sao? Sửa thế nào?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   secret = 16
   guess = input("Bạn đoán: ")
   if guess < secret:
       print("Số bí mật lớn hơn")
   ```
   Khi nhập `20`, Python báo gì? Vì sao? Sửa thế nào?
10. **Tìm lỗi.** Một bạn viết `secret = random.randint(100, 1)`. Python báo
    gì? Vì sao? Sửa thế nào?
11. Trong phiên bản giới hạn 5 lượt, một bạn viết sau vòng lặp:
    `if secret not in guesses: print("Hết lượt!")`. Vì sao phải kiểm tra
    `secret not in guesses` mà không in thông báo thua ngay? Điều gì xảy ra
    nếu người chơi đoán đúng ở lượt thứ 2?
12. Một bạn nói: "`random.seed(2026)` làm số bí mật luôn là 2026." Đúng hay
    sai? Giải thích.

<details>
<summary>Đáp án gợi ý</summary>

1. `import random` nạp module chuẩn `random` để dùng các hàm tạo số ngẫu nhiên.
   `random.seed(a)` khởi tạo bộ sinh số với seed `a` (dãy số lặp lại được);
   `random.randint(1, 100)` trả số nguyên ngẫu nhiên trong khoảng từ 1 đến 100,
   tính cả hai đầu. Đáp án sai thường gặp: nói `seed` trả về số ngẫu nhiên.
2. Có. `randint(a, b)` trả số nguyên `N` thỏa `a <= N <= b`, nên cả 1 và 100
   đều có thể xuất hiện. `randint(10, 5)` báo
   `ValueError: empty range in randint(10, 5)` vì `a > b`.
3. `seed(2026)` đặt hạt giống cho bộ sinh số, làm dãy số ngẫu nhiên giống nhau
   ở mọi lần chạy; nhờ vậy `run.sh` biết trước số bí mật (16) để kiểm tra.
   Khi chơi thật, bỏ dòng `random.seed(...)` (hoặc đổi seed) để mỗi ván ra số
   khác. Đáp án sai thường gặp: nói seed làm mất tính ngẫu nhiên của mọi ván.
4. `input()` luôn trả về `str`, nên `guess` là `"20"`; so sánh `<` giữa chuỗi
   và số báo `TypeError: '<' not supported between instances of 'str' and
   'int'`. `int(input(...))` đổi sang số nguyên trước khi so sánh.
5. `break` thoát vòng lặp `while True`; nếu quên, chương trình in `Đúng rồi!`
   rồi vẫn hỏi `Bạn đoán (1-100): ` tiếp mãi, không kết thúc.
6. Tạo list trước vòng lặp để mỗi lần lặp `append` vào cùng một list, không bị
   tạo list mới rỗng. Số lần đoán là `len(guesses)`. Đáp án sai thường gặp:
   tạo `guesses = []` bên trong vòng lặp nên lịch sử luôn chỉ có 1 phần tử.
7. Các thông báo lần lượt: `Số bí mật nhỏ hơn` (50 > 16), `Số bí mật lớn
   hơn` (10 < 16), `Đúng rồi! Bạn đoán đúng sau 3 lần.`, và
   `Các lần đã đoán: [50, 10, 16]`. Đáp án sai thường gặp: nói 50 < 16 nên in
   "lớn hơn".
8. `NameError: name 'random' is not defined. Did you forget to import
   'random'?` vì chưa nạp module. Sửa: thêm `import random` ở đầu file.
9. `TypeError: '<' not supported between instances of 'str' and 'int'`, vì
   `guess` là chuỗi `"20"`. Sửa: `guess = int(input("Bạn đoán: "))`.
10. `ValueError: empty range in randint(100, 1)`, vì `randint` cần đầu nhỏ
    trước đầu lớn. Sửa: `random.randint(1, 100)`.
11. Vì `while` kết thúc theo hai cách: đoán đúng (có `break`) hoặc hết 5 lượt.
    Nếu đoán đúng ở lượt 2, `secret` đã nằm trong `guesses` nên điều kiện
    `secret not in guesses` sai và không in thông báo thua. In ngay sau vòng
    lặp thì người thắng cũng bị báo thua. Đáp án sai thường gặp: quên rằng
    `break` cũng đi tới dòng sau vòng lặp.
12. Sai. `seed(2026)` không đặt giá trị số bí mật; nó khởi tạo bộ sinh số để
    dãy số lặp lại được. Với seed này, `random.randint(1, 100)` mới trả về 16,
    chứ không phải 2026. Đáp án sai thường gặp: nhầm seed với số bí mật.

</details>
