# Quiz: Bộ nhớ và GC

Trả lời mà không mở lại bài.

1. `heapUsed` 80 MB, `rss` 900 MB. Có thể có gì trong phần chênh lệch?
2. Đồ thị bộ nhớ hình răng cưa. Nhìn vào đâu để biết có rò rỉ?
3. Vì sao V8 chia vùng trẻ và vùng già?
4. Vì sao so hai snapshot dễ hơn đọc một snapshot?
5. Gửi 500 request thì có thêm 500 object `Report` còn sống. Bước tiếp theo là gì?
6. Hàm đã kết thúc, biến cục bộ của nó vẫn còn sống. Cho một nguyên nhân.
7. Tăng `--max-old-space-size` có chữa rò rỉ không? Khi nào nên tăng?
8. Hai rủi ro khi chụp heap snapshot trên máy thật?

<details><summary>Đáp án gợi ý</summary>

1. `Buffer`, bộ nhớ của thư viện C++, vùng heap đã xin nhưng chưa dùng.
2. Đáy của các răng cưa: tăng dần là đáng ngờ.
3. Phần lớn object chết sớm; dọn vùng nhỏ thường xuyên thì rẻ.
4. Chỉ cần nhìn thứ tăng lên sau một việc lặp lại.
5. Tìm ai giữ chúng (Retainers): `Map`, listener, timer.
6. Một callback còn đăng ký, như `setInterval`, mang closure tham chiếu tới biến đó.
7. Không, chỉ hoãn. Tăng khi khối lượng dữ liệu hợp lệ thật sự lớn.
8. Tiến trình dừng trong lúc chụp; file chứa dữ liệu nhạy cảm.

</details>
