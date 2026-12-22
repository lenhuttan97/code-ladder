# Quiz: Fixture và parametrize

Trả lời mà không mở lại bài.

1. Test nhận một fixture bằng cách nào? Có cần `import` fixture trong `conftest.py` không?
2. Viết fixture mở kết nối SQLite trong bộ nhớ và đóng lại sau test.
3. Hàm `shipping(total)` miễn phí từ 200 000. Viết `parametrize` cho ranh giới đó.
4. Bốn bộ dữ liệu trong `parametrize`, bộ thứ hai hỏng. Ba bộ còn lại có chạy không? So với viết vòng `for` trong một test.
5. `scope="module"` nhanh hơn. Vì sao không dùng cho mọi fixture?
6. Test một hàm đọc `os.environ["API_KEY"]` mà không làm ảnh hưởng test khác.
7. Test chạy riêng thì đạt, chạy cả bộ thì hỏng. Nghi ngờ gì trước?
8. `conftest.py` có 30 fixture gọi lẫn nhau. Vấn đề là gì?

<details><summary>Đáp án gợi ý</summary>

1. Ghi tên fixture làm tham số. Không cần `import`.
2. `@pytest.fixture` `def conn(): c = sqlite3.connect(":memory:"); yield c; c.close()`.
3. `@pytest.mark.parametrize(("total", "fee"), [(199_999, 30_000), (200_000, 0)])`.
4. Có, mỗi bộ là một test. Vòng `for` dừng ở lỗi đầu tiên và không cho biết các bộ sau.
5. Các test dùng chung một đối tượng nên ảnh hưởng nhau khi có test sửa nó.
6. `monkeypatch.setenv("API_KEY", "test")`.
7. Trạng thái dùng chung: fixture scope rộng, biến toàn cục, file cố định.
8. Khó biết dữ liệu của một test đến từ đâu; sửa một chỗ hỏng nhiều test.

</details>
