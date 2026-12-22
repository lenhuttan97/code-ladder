# Quiz: List và heap (Hard)

Trả lời mà không mở lại bài.

1. Trộn k danh sách tổng N nút bằng heap: heap có tối đa mấy phần tử, tổng chi phí là bao nhiêu?
2. Đưa `(nút.value, nút)` vào `heapq`. Khi nào lỗi, và lỗi vì sao?
3. Median của luồng: heap nào giữ nửa nhỏ, và nó phải lấy nhanh số nào?
4. Thêm lần lượt 4, 8, 1, 7. Ghi nội dung hai nửa và median sau mỗi lần.
5. Vì sao `add` đưa số mới qua `low` rồi mới sang `high`, thay vì chọn heap ít phần tử hơn?
6. Đảo nhóm k nút: bốn vị trí nào phải nhớ?
7. Danh sách `1 → 2 → 3 → 4 → 5`, `k = 2`. Kết quả là gì?
8. Vì sao phải đếm đủ k nút trước khi đảo?
9. Node.js không có heap. Chọn cách nào cho bài 23 mà vẫn O(N log k)?

<details><summary>Đáp án gợi ý</summary>

1. k phần tử; O(N log k).
2. Khi hai giá trị bằng nhau, Python so tiếp hai nút, mà nút không có phép `<`: `TypeError`.
3. `low`, lấy nhanh số lớn nhất của nửa nhỏ. Trong Python lưu số âm.
4. 4 | – : 4. 4 | 8 : 6. 1, 4 | 8 : 4. 1, 4 | 7, 8 : 5.5.
5. Số mới có thể thuộc nửa kia. Đi qua `low` bảo đảm thứ sang `high` là số lớn nhất của nửa nhỏ.
6. Nút trước nhóm, đầu nhóm, cuối nhóm, nút sau nhóm.
7. `2 → 1 → 4 → 3 → 5`.
8. Nhóm cuối thiếu nút phải giữ nguyên. Đảo rồi mới biết thiếu thì phải đảo lại.
9. Trộn từng cặp, khoảng log₂ k vòng, mỗi vòng N nút.

</details>
