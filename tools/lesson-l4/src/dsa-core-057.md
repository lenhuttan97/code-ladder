title: "Thiết kế quy hoạch động: cùng công thức, ba cách viết"
+ https://docs.python.org/3/library/functools.html#functools.cache
+ https://leetcode.com/problems/longest-common-subsequence/
+ https://leetcode.com/problems/minimum-path-sum/
+ https://leetcode.com/problems/house-robber/
+ https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn top-down hay bottom-up và nêu lý do bằng số trạng thái, độ sâu, nhu cầu truy vết.
2. Nén bảng hai chiều còn một hàng, đúng thứ tự duyệt.
3. Nói rõ cái mất khi nén: không dựng lại được lời giải.
4. Thu nhỏ trạng thái bằng cách hỏi "tương lai cần biết gì về quá khứ?".

# Giải thích

Bài 052 và 053 tập trung tìm công thức truy hồi. Khi có công thức rồi, vẫn còn ba quyết định: tính theo chiều nào, giữ bao nhiêu, và trạng thái có thừa không.

## Top-down và bottom-up

- **Top-down**: đệ quy có ghi nhớ. Viết gần với công thức, chỉ tính trạng thái cần tới. Tốn stack và chi phí gọi hàm.
- **Bottom-up**: điền bảng theo thứ tự. Không lo tràn stack, dễ nén bộ nhớ. Phải tự nghĩ ra thứ tự và thường tính cả ô thừa.

Độ phức tạp trong trường hợp xấu nhất giống nhau.

## Nén bộ nhớ

Nhìn công thức: ô `(i, j)` cần những ô nào? Nếu chỉ cần hàng `i − 1` và hàng `i`, giữ một hàng là đủ. Cái khó là **thứ tự ghi đè**: ghi lên một ô trước khi mọi người cần nó đã đọc xong thì sai.

## Trạng thái là tóm tắt của quá khứ

Trạng thái tốt giữ vừa đủ thông tin để quyết định phần còn lại. Hai quá khứ khác nhau mà dẫn tới cùng lựa chọn tương lai thì nên chung một trạng thái.

# Ví dụ

## Ví dụ mẫu (I Do): dãy con chung dài nhất, ba cách

Đề (tóm tắt) **1143. Longest Common Subsequence** (https://leetcode.com/problems/longest-common-subsequence/): tìm độ dài dãy con chung dài nhất của hai chuỗi.

@@func lcs.py lcs_top_down,lcs_table,lcs_one_row

So bằng số (`compare.py`):

@@code compare.py

@@out compare.py

Đọc kết quả:

1. Hai chuỗi giống hệt nhau: top-down chỉ đi theo đường chéo, 301 trạng thái. Bottom-up luôn điền đủ 90 601 ô. Top-down lợi khi phần lớn trạng thái không tới được.
2. Hai chuỗi ngẫu nhiên: top-down thăm hơn 70% số ô. Lợi thế không còn đáng kể, trong khi mỗi lần gọi hàm và tra cache đắt hơn một phép gán vào bảng.
3. Bản một hàng giữ 301 số thay cho 90 601.

Bản một hàng cần biến `diagonal`. Khi xử lý cột `j`, ô `row[j - 1]` đã là giá trị của hàng mới, nên giá trị cũ ở góc chéo phải được cất đi trước khi bị ghi đè.

**Cái mất**: `read_back` dựng lại chuỗi `tabe` bằng cách lần ngược từ góc cuối bảng. Chỉ còn một hàng thì không lần ngược được.

@@func lcs.py read_back

| Tình huống | Nên chọn |
|---|---|
| Nhiều trạng thái không tới được, hoặc thứ tự điền khó nghĩ | top-down |
| Độ sâu lên tới hàng chục nghìn | bottom-up |
| Chỉ cần giá trị tối ưu, bộ nhớ chật | bottom-up nén |
| Cần chỉ ra lời giải cụ thể | giữ đủ bảng, hoặc lưu lựa chọn ở mỗi ô |

## Cùng làm (We Do): đường đi rẻ nhất trên lưới

Đề (tóm tắt) **64. Minimum Path Sum** (https://leetcode.com/problems/minimum-path-sum/): đi từ góc trên trái xuống góc dưới phải, chỉ sang phải hoặc xuống, tổng nhỏ nhất. Công thức: `best[i][j] = grid[i][j] + min(best[i-1][j], best[i][j-1])`. Nén còn một hàng:

```python
for line in grid:
    row[0] += line[0]
    for column in range(1, len(line)):
        row[column] = min(____, ____) + line[column]
```

Gợi ý: trước khi gán, `row[column]` đang giữ giá trị của hàng nào? Còn `row[column - 1]`?

Đáp án: `row[column]` là ô phía trên (hàng cũ), `row[column - 1]` là ô bên trái (hàng mới). Không cần biến tạm, vì công thức không dùng góc chéo.

@@func solutions.py min_path_sum

## Tự làm (You Do)

1. **198. House Robber** (https://leetcode.com/problems/house-robber/): không lấy hai nhà kề nhau. Bảng một chiều rút xuống còn mấy số?
2. **309. Best Time to Buy and Sell Stock with Cooldown** (https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/): bán xong phải nghỉ một ngày. Trạng thái `(ngày, giá đã mua)` có O(n²) ô. Tương lai có cần biết đúng giá đã mua không?

@@func solutions.py rob,best_time_with_cooldown

Bài 1 chỉ cần hai số. Bài 2: gộp giá mua vào tiền lãi, nên chỉ còn ba tình trạng là đang giữ, vừa bán, đang nghỉ. O(n²) trạng thái thành 3 số.

# Khác ở Java và Node.js

**Java**: không có `@cache`; dùng mảng `int[][]` điền sẵn −1 để đánh dấu "chưa tính", hoặc `Integer[][]` với `null`. `HashMap` với khóa ghép chậm hơn nhiều. Độ sâu đệ quy phụ thuộc kích thước stack của luồng (`-Xss`), và vượt quá thì gặp `StackOverflowError`.

**Node.js**: cũng dùng mảng; `Array(n).fill([])` khiến mọi hàng là **cùng một** mảng, phải viết `Array.from({ length: n }, () => Array(m).fill(0))`. Vượt độ sâu thì gặp `RangeError: Maximum call stack size exceeded`.

# Lỗi hay gặp

## 1. Top-down với độ sâu lớn

`broken_recursion.py`:

@@code broken_recursion.py

@@out broken_recursion.py

Vì sao: ghi nhớ làm giảm số lần tính, không làm giảm độ sâu. Lần gọi đầu tiên vẫn đi thẳng xuống tận đáy. Sửa: viết bottom-up. Ở đây chỉ cần hai biến.

## 2. Nén sai thứ tự

@@code misconceptions.py

@@out misconceptions.py

Một món nặng 3, giá trị 10, túi chứa 9. Đáp án đúng là 10, vì món đó chỉ có một. Duyệt xuôi đọc `row[room - weight]` **đã có** món này, nên lấy nó ba lần. Duyệt ngược thì đọc giá trị của vòng trước.

Duyệt xuôi lại đúng cho bài mỗi món được lấy không giới hạn, như bài đổi tiền.

## 3. Nén bộ nhớ ngay từ đầu

Bản một hàng khó đọc và khó gỡ lỗi. Sửa: viết bản đủ bảng, có test. Chỉ nén khi bộ nhớ là vấn đề thật, rồi so hai bản trên dữ liệu ngẫu nhiên như `test_solutions.py`.

## 4. Trạng thái thừa

Mang theo cả danh sách đã chọn trong trạng thái làm số trạng thái tăng theo hàm mũ. Hỏi lại: quyết định tiếp theo cần đúng những gì?

# Tóm tắt

- Top-down chỉ tính ô cần; bottom-up không lo stack và dễ nén.
- Nén được khi công thức chỉ nhìn lại vài hàng; thứ tự duyệt quyết định đúng sai.
- Nén xong thì không truy vết được lời giải.
- Trạng thái chỉ giữ điều tương lai cần biết.

Bài tiếp theo: `058-pattern-recognition`, gặp đề lạ thì bắt đầu từ đâu.
=====QUIZ
# Quiz: Thiết kế quy hoạch động

Trả lời mà không mở lại bài.

1. Khi nào top-down tính ít ô hơn hẳn bottom-up? Cho một ví dụ.
2. Ghi nhớ có giúp tránh tràn stack không? Vì sao?
3. Công thức `f[i][j]` dùng `f[i-1][j-1]` và `f[i-1][j]`. Nén còn một hàng thì duyệt `j` theo chiều nào nếu không dùng biến tạm?
4. Vì sao bản một hàng của LCS cần cất giá trị `diagonal`?
5. Túi 0/1, duyệt sức chứa từ nhỏ tới lớn. Kết quả sai kiểu gì?
6. Bạn cần in ra chính dãy con chung, không chỉ độ dài. Lựa chọn nào không dùng được?
7. Bài mua bán cổ phiếu có trạng thái `(ngày, giá đã mua)`. Vì sao bỏ được giá đã mua?
8. Kể thứ tự làm việc an toàn khi cần một bản DP nén bộ nhớ.

<details><summary>Đáp án gợi ý</summary>

1. Khi nhiều trạng thái không tới được, như LCS của hai chuỗi giống hệt nhau: chỉ đường chéo được thăm.
2. Không. Nó giảm số lần tính lại; lần đi xuống đầu tiên vẫn sâu như cũ.
3. Từ lớn xuống nhỏ, để `f[j-1]` vẫn là giá trị của hàng trước.
4. Khi tới cột `j`, `row[j-1]` đã bị ghi giá trị hàng mới, trong khi công thức cần giá trị cũ ở góc chéo.
5. Một món bị lấy nhiều lần, vì ô vừa cập nhật được đọc lại trong cùng vòng.
6. Bản chỉ giữ một hàng, vì không còn dữ liệu để lần ngược.
7. Trừ giá mua vào tiền lãi ngay lúc mua. Sau đó mọi lần mua chỉ khác nhau ở số lãi, nên giữ số lớn nhất.
8. Viết đủ bảng, test với vét cạn, nén, rồi so bản nén với bản đủ bảng trên dữ liệu ngẫu nhiên.

</details>
