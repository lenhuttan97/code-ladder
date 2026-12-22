# Quiz: Debug bằng inspector

Trả lời mà không mở lại bài.

1. `--inspect` và `--inspect-brk` khác nhau thế nào? Mỗi cái hợp với lỗi nào?
2. Mô tả các bước để dừng server đúng lúc xử lý một request cụ thể.
3. Vì sao `?shipping=15000` làm tổng tiền thành chuỗi dài?
4. Vòng lặp 10 000 phần tử, lỗi ở một phần tử. Làm sao để không phải bấm Continue 10 000 lần?
5. Logpoint khác `console.log` ở điểm nào?
6. Vì sao `--inspect=0.0.0.0` trên máy chủ là lỗ hổng nghiêm trọng?
7. Trong stack trace có dòng `at async loadUser`. Chữ `async` cho biết gì?
8. Vì sao không nên đặt breakpoint trên máy chủ đang có khách?

<details><summary>Đáp án gợi ý</summary>

1. `--inspect` chạy bình thường và cho nối vào sau; `--inspect-brk` dừng ở dòng đầu, dùng cho lỗi lúc khởi động.
2. Chạy với `--inspect`, nối DevTools hoặc VS Code, đặt breakpoint, rồi gửi request.
3. `searchParams.get` trả về chuỗi; chuỗi cộng số là nối chuỗi.
4. Breakpoint có điều kiện.
5. Không phải sửa code, không phải khởi động lại, không sợ quên xóa.
6. Người nối được vào đó chạy được code tùy ý trong tiến trình.
7. Hàm đó đang chờ (`await`) ở dòng ấy.
8. Một luồng duy nhất bị dừng thì mọi request đều phải chờ.

</details>
