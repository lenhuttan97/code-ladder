# Quiz: Băm song song

Trả lời mà không mở lại bài.

1. Vì sao băm bằng stream thay vì `readFile`? Tính thử với 8 worker và file 2 GB.
2. Vì sao worker gửi lỗi về thay vì để nó ném ra?
3. "Mỗi worker tự xin việc" tốt hơn "chia đều từ đầu" ở điểm nào?
4. Vì sao xử lý file lớn trước?
5. Bản song song chỉ nhanh gấp 2 với 4 luồng. Nêu hai lý do.
6. Làm sao tin rằng bản song song đúng?
7. Hai file khác tên có cùng mã băm. Kết luận gì?
8. Vì sao in tiến độ ra `stderr`?

<details><summary>Đáp án gợi ý</summary>

1. Bộ nhớ: `readFile` cần khoảng 16 GB; stream chỉ vài chục KB cho mỗi luồng.
2. Lỗi không bắt làm worker chết, và mất luôn các việc sau.
3. Luồng nhanh làm nhiều hơn, không ai ngồi chờ.
4. Để cuối cùng chỉ còn việc nhỏ, các luồng xong gần như cùng lúc.
5. Chi phí khởi động worker; tranh chấp đĩa hoặc bộ nhớ; việc không chia đều hoàn toàn.
6. So kết quả với bản tuần tự và với một công cụ độc lập như `sha256sum`.
7. Gần như chắc chắn cùng nội dung.
8. `stdout` dành cho kết quả, có thể được chuyển vào file hoặc chương trình khác.

</details>
