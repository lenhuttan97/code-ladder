# Quiz: Heap

1. Nêu hai luật của min-heap. Khác BST ở điểm nào?
2. Vì sao heap lưu được trong mảng mà không cần con trỏ?
3. Nút ở vị trí 5: cha và hai con ở đâu?
4. `[1, 4, 2, 8, 5, 3]` có phải min-heap không? `[1, 4, 2, 3]`?
5. Từ `[2, 5, 3, 9, 6]`, `push(1)`. Viết mảng sau mỗi lần đổi chỗ.
6. Từ `[2, 5, 3, 9, 6]`, `pop()`. Mảng còn lại là gì?
7. Vì sao `pop` đưa phần tử cuối lên gốc?
8. Vì sao dựng heap từ dưới lên chỉ tốn O(n)?
9. **Tìm lỗi.** In `PriorityQueue` trong Java thấy thứ tự lộn xộn. Có phải lỗi không?
10. Cần 10 số lớn nhất trong một tỷ số, không đủ bộ nhớ để chứa hết. Dùng heap thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Hình dạng đầy từ trên xuống, trái sang phải; cha không lớn hơn con. BST có thứ tự trái < nút < phải, heap thì hai con không có thứ tự.
2. Cây không có lỗ hổng nên vị trí cha và con tính được bằng công thức.
3. Cha 2; con 11 và 12.
4. Có. Không: vị trí 3 (3) nhỏ hơn cha vị trí 1 (4).
5. `[2,5,3,9,6,1]` → `[2,5,1,9,6,3]` → `[1,5,2,9,6,3]`.
6. Đưa 6 lên gốc: `[6,5,3,9]`, đổi với 3: `[3,5,6,9]`.
7. Bỏ phần tử cuối thì hình dạng vẫn đầy đặn; đưa con lên sẽ tạo lỗ ở giữa.
8. Nửa số nút là lá không phải làm gì; càng lên cao càng ít nút. Tổng quãng đường chìm tỉ lệ với n.
9. Không. Chỉ phần tử đầu được bảo đảm; dùng `poll()` để lấy theo thứ tự.
10. Giữ min-heap 10 phần tử: số mới lớn hơn gốc thì thay gốc. Bộ nhớ O(10), thời gian O(n log 10).

</details>
