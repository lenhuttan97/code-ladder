# Quiz: Cây

1. Cây khác danh sách liên kết ở điểm nào?
2. Trong cây thư mục ở mục 2, nút nào là gốc, nút nào là lá? Độ sâu của `Tết 2026`
   là bao nhiêu?
3. Vì sao nói cây là cấu trúc đệ quy? Viết bằng lời hàm tính chiều cao của cây.
4. Cây nhị phân và cây nhị phân tìm kiếm khác nhau ở đâu?
5. Cây sau có phải BST không? Vì sao?

   ```
            50
          /    \
        30      70
          \
           60
   ```

6. Thêm lần lượt 40, 20, 60, 10, 30, 50, 70, 35 vào BST rỗng. Vẽ cây. Chiều cao
   bao nhiêu?
7. Trên cây ở câu 6, ghi đường đi khi tìm 35 và khi tìm 55.
8. Viết kết quả duyệt trước, giữa, sau của cây ở câu 6.
9. Thêm 1, 2, 3, 4, 5 theo đúng thứ tự vào BST rỗng thì cây trông thế nào? Tìm 5
   tốn mấy bước so sánh?
10. Cần lưu mã sản phẩm, thêm xóa liên tục, và thường hỏi "mã nhỏ nhất lớn hơn
    hoặc bằng 1000 là mã nào?". Chọn bảng băm hay BST cân đối? Vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. Danh sách liên kết xếp thành một hàng: mỗi nút có nhiều nhất một nút kế tiếp.
   Cây phân nhánh: một nút có thể có nhiều con.
2. Gốc: `Ổ D`. Lá: `Toán`, `Văn`, `Tết 2026`, `Nhạc`. `Tết 2026` sâu 2
   (`Ổ D` → `Ảnh` → `Tết 2026`).
3. Mỗi nút con là gốc của một cây nhỏ hơn. `chieuCao(nút)`: nếu nút không có con
   thì trả về 0; ngược lại trả về 1 + chiều cao lớn nhất trong các cây con.
4. Cây nhị phân chỉ giới hạn mỗi nút tối đa hai con. BST thêm luật: mọi giá trị
   ở cây con trái nhỏ hơn nút, mọi giá trị ở cây con phải lớn hơn nút.
5. Không. 60 nằm ở cây con **trái** của 50 nên phải nhỏ hơn 50, dù so với cha
   trực tiếp là 30 thì 60 đứng bên phải là đúng.
6. Cây cao 3:

   ```
              40
            /    \
          20      60
         /  \    /  \
       10   30  50   70
              \
               35
   ```

7. Tìm 35: 40 → 20 → 30 → 35 (thấy). Tìm 55: 40 → 60 → 50 → định rẽ phải nhưng
   không có con: không có 55.
8. Trước: 40, 20, 10, 30, 35, 60, 50, 70. Giữa: 10, 20, 30, 35, 40, 50, 60, 70.
   Sau: 10, 35, 30, 20, 50, 70, 60, 40.
9. Một nhánh lệch phải: 1 → 2 → 3 → 4 → 5, giống danh sách liên kết. Tìm 5 phải so
   với cả 5 nút: `O(n)`.
10. BST cân đối. Bảng băm không giữ thứ tự nên phải xét hết các mã; BST cân đối
    trả lời câu "gần nhất lớn hơn hoặc bằng" trong `O(log n)`, thêm xóa cũng
    `O(log n)`.

</details>
