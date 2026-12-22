# Quiz: Buffer

1. Buffer chứa gì? Mỗi phần tử có giá trị trong khoảng nào?
2. Vì sao `"đá".length` là 2 mà UTF-8 cần 4 byte?
3. Hex và base64 dùng để làm gì? Cái nào gọn hơn?
4. Base64 có bảo vệ được dữ liệu không?
5. **Đoán output.** `console.log(Buffer.from("AB")[0], Buffer.from("AB").toString("hex"));`
6. Vì sao kiểm tra byte đầu đáng tin hơn đuôi file?
7. **Tìm lỗi.** Chữ có dấu thỉnh thoảng thành ký tự lạ khi tải file lớn, file nhỏ thì không. Vì sao?
8. **Tìm lỗi.** `if (a === b)` với hai Buffer cùng nội dung luôn sai. Sửa.
9. `Buffer.subarray` và `Array.slice` khác nhau thế nào?
10. Ảnh 300 KB chuyển sang base64 thì nặng khoảng bao nhiêu?

<details>
<summary>Đáp án gợi ý</summary>

1. Dãy byte; 0 tới 255.
2. `length` đếm đơn vị ký tự; `đ` và `á` mỗi chữ 2 byte trong UTF-8.
3. Viết byte thành chữ để gửi qua nơi chỉ nhận văn bản. Base64 gọn hơn.
4. Không, ai cũng giải ngược được.
5. `65 4142`.
6. Đuôi đổi tùy ý được; byte đầu là một phần của định dạng.
7. Mảnh dữ liệu cắt giữa một chữ nhiều byte và được đổi sang chuỗi riêng lẻ. Ghép byte trước.
8. `a.equals(b)`.
9. `subarray` dùng chung vùng nhớ; `slice` của mảng tạo bản sao.
10. Khoảng 400 KB (tăng một phần ba).

</details>
