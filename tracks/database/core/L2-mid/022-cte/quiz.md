# Quiz: CTE

Trả lời mà không mở lại bài.

1. CTE giải quyết hai khó khăn nào của truy vấn con lồng nhau?
2. CTE và view giống nhau ở đâu, khác nhau ở đâu?
3. Kể tên hai phần của một CTE đệ quy. Việc lặp dừng khi nào?
4. Đoán kết quả:

   ```sql
   WITH RECURSIVE s(n) AS (
       SELECT 1
       UNION ALL
       SELECT n * 2 FROM s WHERE n < 20
   )
   SELECT n FROM s;
   ```

5. Bảng `employees (id, name, manager_id)`. Điền điều kiện `JOIN` để lấy mọi cấp dưới (trực tiếp
   và gián tiếp) của nhân viên 1:

   ```sql
   WITH RECURSIVE team(id, name) AS (
       SELECT id, name FROM employees WHERE id = 1
       UNION ALL
       SELECT employees.id, employees.name
       FROM employees JOIN team ON ____ = ____
   )
   SELECT name FROM team;
   ```

6. Cũng bảng đó, muốn đi từ một nhân viên lên giám đốc thì điều kiện `JOIN` đổi thế nào?
7. Câu sau sai ở đâu?

   ```sql
   WITH totals AS (SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller);
   SELECT * FROM totals;
   ```

8. Truy vấn đệ quy chạy mãi không dừng trên dữ liệu thật dù chạy tốt trên dữ liệu mẫu. Nguyên nhân
   có khả năng nhất là gì? Nêu hai cách chặn.
9. Khi CTE có cột `depth` tăng mỗi vòng, vì sao `UNION` không còn chặn được vòng lặp?

<details><summary>Đáp án gợi ý</summary>

1. Phải đọc từ trong ra ngoài, và phải chép lại cùng một truy vấn con nhiều lần.
2. Cả hai đều là truy vấn có tên. View lưu lâu dài và dùng được ở mọi câu lệnh; CTE chỉ sống trong
   một câu lệnh.
3. Phần khởi đầu và phần lặp. Dừng khi một vòng không sinh hàng mới.
4. `1, 2, 4, 8, 16, 32`. Hàng 16 vẫn thỏa `n < 20` nên sinh ra 32; hàng 32 thì không. Sai hay gặp:
   dừng ở 16.
5. `employees.manager_id = team.id`.
6. `employees.id = team.manager_id`, và `team` phải có thêm cột `manager_id`.
7. Dấu `;` sau CTE. CTE phải nằm chung một câu lệnh với `SELECT` dùng nó.
8. Dữ liệu có vòng (A là cha của B, B là cha của A). Dùng `UNION` thay `UNION ALL`, hoặc giới hạn
   độ sâu.
9. Mỗi vòng `depth` khác đi nên hàng nào cũng là hàng mới, `UNION` không thấy trùng.

</details>
