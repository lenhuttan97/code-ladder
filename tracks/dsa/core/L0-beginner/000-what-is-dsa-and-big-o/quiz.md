# Quiz: DSA là gì? Big-O

1. Cấu trúc dữ liệu và thuật toán khác nhau thế nào? Cho mỗi thứ một ví dụ đời
   thường.
2. Vì sao không đo tốc độ thuật toán bằng số giây?
3. Danh sách 1.000.000 thí sinh đã xếp vần. Tìm lần lượt thì xấu nhất mất bao nhiêu
   lần so? Mở giữa, bỏ một nửa thì khoảng bao nhiêu lần?
4. Cách "mở giữa, bỏ một nửa" cần điều kiện gì? Chuyện gì xảy ra nếu thiếu
   điều kiện đó?
5. Xếp các Big-O sau từ nhanh tới chậm: `O(n²)`, `O(1)`, `O(n log n)`, `O(n)`,
   `O(log n)`.
6. Ước lượng Big-O cho từng việc:
   a. Tìm chiếc áo đỏ trong một đống quần áo không xếp.
   b. Mở tủ khóa số 37 trong dãy tủ có đánh số.
   c. Tra một từ trong từ điển giấy.
   d. Kiểm tra trong lớp có hai bạn trùng tên không, bằng cách so từng cặp.
7. Một cách làm tốn `3n + 100` bước. Viết Big-O của nó và giải thích vì sao.
8. Dữ liệu tăng từ 1.000 lên 1.000.000 phần tử. Cách `O(n)` chậm đi bao nhiêu
   lần? Cách `O(n²)` chậm đi bao nhiêu lần?
9. "Tên cần tìm nằm ngay đầu danh sách, nên tìm lần lượt là `O(1)`." Câu này sai
   ở đâu?
10. Cho một ví dụ về đánh đổi bộ nhớ lấy thời gian.

<details>
<summary>Đáp án gợi ý</summary>

1. Cấu trúc dữ liệu là cách sắp xếp dữ liệu (tủ chia ngăn, danh sách lớp xếp vần).
   Thuật toán là dãy bước xử lý (công thức nấu ăn, cách tìm tên trong danh sách đã xếp vần).
2. Số giây phụ thuộc máy. Ta cần đo cách làm: số bước tăng thế nào khi dữ liệu
   lớn lên. Kiểu tăng không đổi dù chạy trên máy nào.
3. Tìm lần lượt: 1.000.000 lần. Mở giữa: khoảng 20 lần (2²⁰ ≈ 1 triệu).
4. Dữ liệu phải đã sắp xếp. Nếu lộn xộn, so với phần tử ở giữa không cho biết
   nên bỏ nửa nào, nên không bỏ được nửa nào cả.
5. `O(1)` < `O(log n)` < `O(n)` < `O(n log n)` < `O(n²)`.
6. a. `O(n)`: phải xem từng chiếc. b. `O(1)`: biết số, đi thẳng tới.
   c. `O(log n)`: từ điển xếp theo vần, mở giữa rồi thu hẹp dần.
   d. `O(n²)`: mỗi bạn so với từng bạn còn lại.
7. `O(n)`. Bỏ hằng số (3 và 100); khi `n` rất lớn, kiểu tăng vẫn là tuyến tính.
8. `O(n)`: chậm đi 1.000 lần. `O(n²)`: chậm đi 1.000 × 1.000 = 1.000.000 lần.
9. Đó là trường hợp may mắn. Big-O thường nói về trường hợp xấu nhất: tên có
   thể nằm cuối, phải đọc cả `n` tên, nên vẫn là `O(n)`.
10. Tìm hai bạn trùng ngày sinh: ghi ngày sinh đã gặp ra giấy (tốn `O(n)` bộ
    nhớ) để mỗi bạn mới chỉ cần tra giấy, thay vì so với từng bạn (`O(n²)`).

</details>
