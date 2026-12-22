# Quiz: pytest cơ bản

Trả lời mà không mở lại bài.

1. pytest chạy những hàm nào trong những file nào?
2. Viết test cho `is_even(n)` với một trường hợp đúng, một trường hợp sai, và số 0.
3. Báo cáo ghi `assert 95 == 90` và `where 95 = total([50, 45])`. Bạn biết được gì?
4. Viết test kiểm tra `withdraw(-1)` ném `ValueError`, và số dư không đổi.
5. Vì sao test này vô dụng?

   ```python
   def test_total():
       total([1, 2]) == 3
   ```

6. `assert 0.1 + 0.2 == 0.3` hỏng. Sửa thế nào?
7. Lệnh nào chỉ chạy các test có chữ "login"? Lệnh nào chỉ chạy lại test vừa hỏng?
8. Hàm chia đều tiền cho n người. Kể bốn trường hợp nên test.

<details><summary>Đáp án gợi ý</summary>

1. Hàm `test_*` trong file `test_*.py`.
2. `assert is_even(4)`, `assert not is_even(3)`, `assert is_even(0)`.
3. Hàm trả về 95 trong khi test mong 90; với đầu vào `[50, 45]` thì chính test có thể viết sai.
4. `with pytest.raises(ValueError): account.withdraw(-1)`, rồi `assert account.balance == 100`.
5. Thiếu `assert`: kết quả so sánh bị bỏ đi, test luôn đạt.
6. `assert 0.1 + 0.2 == pytest.approx(0.3)`.
7. `pytest -k login`; `pytest --lf`.
8. Chia hết; chia có dư; n bằng 1; n bằng 0 hoặc âm.

</details>
