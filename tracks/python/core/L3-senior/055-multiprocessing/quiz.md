# Quiz: Đa tiến trình

Trả lời mà không mở lại bài.

1. Vì sao tiến trình tăng tốc được phép tính mà thread thì không?
2. Tiến trình con chạy `results.append(1)` lên một danh sách toàn cục. Tiến trình chính thấy gì? Có lỗi không?
3. pickle dùng để làm gì ở đây? Kể một thứ không pickle được.
4. Dùng `pool.map(lambda n: n + 1, range(1_000_000))`. Kể hai vấn đề.
5. `chunksize` thay đổi điều gì?
6. Vì sao chia thành 32 phần cho 4 tiến trình thường tốt hơn chia đúng 4 phần?
7. Chuyện gì xảy ra nếu tạo `Pool` ngoài `if __name__ == "__main__"` trên Python 3.14? Vì sao?
8. `multiprocessing.Value` đã dùng chung bộ nhớ. Vì sao vẫn cần `get_lock()`?
9. Cần xử lý 200 file lớn. Gửi gì cho tiến trình con, nhận gì về?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi tiến trình có GIL riêng, chạy trên nhân riêng.
2. Danh sách vẫn rỗng, không có lỗi. Tiến trình con sửa bản sao của nó.
3. Đổi đối tượng thành byte để gửi. `lambda`, kết nối database, file đang mở, khóa.
4. `lambda` không pickle được; phép cộng quá rẻ so với phí gửi.
5. Số phần tử gộp vào mỗi lần gửi. Lớn hơn thì ít lần gửi hơn.
6. Các phần nặng nhẹ khác nhau; tiến trình xong sớm lấy thêm phần khác.
7. `RuntimeError`: tiến trình con nạp lại module chính và lại định sinh tiến trình.
8. `value += 1` vẫn là đọc rồi ghi, hai tiến trình có thể xen vào nhau.
9. Gửi đường dẫn; nhận kết quả nhỏ hoặc chỉ trạng thái. Tiến trình con tự đọc và ghi file.

</details>
