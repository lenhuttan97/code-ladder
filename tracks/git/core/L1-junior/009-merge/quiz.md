# Quiz: Gộp nhánh

1. Muốn đưa `feature` vào `main`: đứng ở đâu, gõ gì?
2. Khi nào fast-forward xảy ra được? Có commit mới không?
3. Merge commit khác commit thường ở điểm nào?
4. "Tổ tiên chung" dùng để làm gì khi gộp?
5. **Đoán.** Tạo `a` và `b` từ `main`, mỗi nhánh một commit. Gộp `a` rồi gộp `b`. Mỗi lần là loại gì?
6. Vẽ lại đồ thị từ output này:
   ```
   *   Merge branch 'x'
   |\
   | * X1
   * | M1
   |/
   * Base
   ```
7. `--no-ff` có lợi gì? Bất lợi gì?
8. **Tìm lỗi.** Gộp xong, `main` không có gì mới, còn nhánh tính năng lại có thêm commit của `main`. Đã làm sai gì?
9. Vì sao `git reset --hard ORIG_HEAD` chỉ nên dùng khi chưa push?
10. `git merge --ff-only` hữu ích lúc nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Đứng ở `main`, `git merge feature`.
2. Khi nhánh nhận chưa có commit mới từ lúc tách. Không.
3. Có hai cha.
4. So từng bên với nó để biết bên nào đã đổi gì.
5. `a`: fast-forward. `b`: merge commit, vì `main` đã dời.
6. Từ Base rẽ hai đường: M1 trên nhánh nhận, X1 trên `x`; nhập lại ở merge commit.
7. Thấy rõ nhóm commit của một tính năng và dễ hoàn tác cả nhóm; đổi lại lịch sử nhiều commit hơn.
8. Đứng ở nhánh tính năng và gộp `main` vào nó.
9. Người khác có thể đã lấy commit gộp đó về; viết lại lịch sử làm repo của họ lệch.
10. Khi muốn chắc `main` chỉ tiến thẳng, ví dụ cập nhật `main` ở máy mình.

</details>
