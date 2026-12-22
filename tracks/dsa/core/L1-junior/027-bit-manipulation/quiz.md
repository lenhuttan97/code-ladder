# Quiz: Thao tác bit

1. Đổi 22 sang nhị phân; đổi `101101` sang thập phân.
2. Tính `1101 & 0111`, `1101 | 0111`, `1101 ^ 0111`.
3. `5 << 3` và `40 >> 2` bằng bao nhiêu? Nhân chia với số nào?
4. Vì sao XOR cả dãy tìm được số lẻ cặp? Nếu các số khác xuất hiện **ba** lần thì sao?
5. Theo dõi `count_ones(0b10110)`: giá trị `n` sau mỗi vòng.
6. Tính `ones[13]` từ `ones[6]` theo công thức bài 338.
7. Tìm số thiếu còn cách cộng `n(n+1)/2` rồi trừ tổng. Trong Java, cách nào an toàn hơn với `n` lớn?
8. **Tìm lỗi.** `if n & 1 == 0:` trong JavaScript (viết `if (n & 1 == 0)`) luôn sai. Vì sao?
9. **Tìm lỗi.** Java đếm bit của số âm bằng `while (n != 0) { ...; n = n >> 1; }` chạy mãi.
10. Một số nguyên lưu 32 công tắc. Viết biểu thức bật công tắc thứ `k`, tắt nó, và đảo nó.

<details>
<summary>Đáp án gợi ý</summary>

1. `10110`; 45.
2. `0101`, `1111`, `1010`.
3. 40 (nhân 8); 10 (chia 4).
4. Các cặp triệt tiêu thành 0. Ba lần thì còn lại một bản, không triệt tiêu được; cần cách khác.
5. `10110` → `10100` → `10000` → `0`. Ba vòng.
6. 13 = `1101`, `13 >> 1 = 6`, `ones[6] = 2`, bit cuối 1: 3.
7. XOR, vì tổng có thể tràn `int`.
8. `==` ưu tiên hơn `&`: thành `n & (1 == 0)`, tức `n & false` = 0. Viết `(n & 1) === 0`. (Trong Python thì `&` ưu tiên hơn `==` nên vẫn đúng.)
9. `>>` giữ bit dấu nên số âm không bao giờ về 0. Dùng `>>>`.
10. `x | (1 << k)`, `x & ~(1 << k)`, `x ^ (1 << k)`.

</details>
