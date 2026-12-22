# Quiz: Mini-project sổ liên lạc

1. Vì sao mỗi người có `id` thay vì dùng tên làm khóa?
2. Vì sao phải làm sạch trước khi kiểm tra trùng?
3. `addContact` trả về mảng mới. Nêu hai lợi ích so với `push`.
4. Đọc `/^0\d{9}$/`: chuỗi nào khớp trong `"0123456789"`, `"123456789"`, `"01234567890"`?
5. `some`, `find`, `filter` khác nhau ở kết quả trả về thế nào?
6. **Đoán output.**
   ```js
   const a = [{ id: 1, n: "x" }];
   const b = a.map((c) => (c.id === 1 ? { ...c, n: "y" } : c));
   console.log(a[0].n, b[0].n);
   ```
7. **Tìm lỗi.** Thêm người thành công mà danh sách vẫn rỗng. Chỗ gọi thiếu gì?
8. **Tìm lỗi.** Hai người cùng `id` 3 sau khi xóa rồi thêm. Sửa `nextId` thế nào?
9. `load` trả về `[]` khi chuỗi hỏng. Rủi ro gì nếu ngay sau đó chương trình tự lưu?
10. Muốn đổi cách lưu từ chuỗi JSON sang cơ sở dữ liệu, những hàm nào phải sửa, hàm nào không?

<details>
<summary>Đáp án gợi ý</summary>

1. Tên có thể trùng hoặc đổi; `id` thì không.
2. Cùng một số viết hai kiểu sẽ bị coi là khác nhau.
3. Bản cũ còn để so hoặc hoàn tác; nơi khác đang giữ danh sách không bị thay đổi bất ngờ.
4. Chỉ `"0123456789"`.
5. Đúng/sai; phần tử đầu tiên hoặc `undefined`; mảng mọi phần tử thỏa.
6. `x y`.
7. Gán lại: `contacts = result.contacts`.
8. Lấy `id` lớn nhất cộng 1, không dùng độ dài.
9. Ghi đè dữ liệu hỏng (có thể còn cứu được) bằng danh sách rỗng. Nên báo và giữ file cũ.
10. Sửa `save` và `load`. `addContact`, `search`, `removeContact` không đụng tới cách lưu.

</details>
