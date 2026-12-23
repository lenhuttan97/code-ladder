title: Đồ thị: DFS, BFS và BFS nhiều nguồn

# Mục tiêu

Sau bài này, người học làm được:

1. Coi một lưới ô vuông là đồ thị và viết hàm liệt kê ô kề.
2. Chọn DFS hay BFS dựa trên câu hỏi: "tới được không?" hay "xa bao nhiêu?".
3. Đánh dấu "đã thăm" đúng lúc để mỗi đỉnh chỉ vào hàng đợi một lần.
4. Đảo chiều bài toán: xuất phát từ đích, hoặc từ nhiều nguồn cùng lúc.

# Giải thích

Bài 017 đã cài BFS và DFS trên danh sách kề. Bài 035 duyệt cây. Đồ thị khác cây ở một điểm: có thể **quay lại chỗ cũ**.
Không nhớ những đỉnh đã thăm thì chương trình đi vòng mãi.

## Lưới là đồ thị

Trong lưới, mỗi ô là một đỉnh, và nó kề với tối đa 4 ô trên, dưới, trái, phải. Không cần dựng danh sách kề; một hàm
sinh ra các ô kề hợp lệ là đủ. Viết hàm này một lần thì các bài lưới đều gọn đi:

@@func solutions.py neighbors

## DFS hay BFS?

| Câu hỏi | Dùng |
|---|---|
| Có tới được không? Vùng này to bao nhiêu? | DFS hoặc BFS đều được |
| Ít bước nhất là mấy? | BFS |

BFS đi theo từng lớp: mọi ô cách 1 bước, rồi mọi ô cách 2 bước. Vì vậy lần đầu tới một ô là bằng đường ngắn nhất, miễn
là mỗi bước có giá như nhau.

## Nhiều nguồn, và đi ngược

- **Nhiều nguồn**: hỏi "ô này cách nguồn **gần nhất** bao xa?" thì đưa mọi nguồn vào hàng đợi từ đầu. Chỉ cần một lần
  BFS, không phải mỗi nguồn một lần.
- **Đi ngược**: hỏi "từ mỗi ô có tới biển không?" thì đi từ biển vào, một lần cho mọi ô.

# Ví dụ

## Ví dụ mẫu (I Do)

### 200. Number of Islands

Đề (tóm tắt): lưới gồm đất `"1"` và nước `"0"`. Đếm số đảo, mỗi đảo là một cụm đất kề nhau. Đề gốc: @@lc 200

Gặp một ô đất chưa thăm nghĩa là có đảo mới. Đi hết đảo đó để các ô của nó không bị đếm lại.

@@func solutions.py num_islands

Ô được đánh dấu **khi đưa vào stack**, không phải khi lấy ra. Thời gian và bộ nhớ O(m · n). Bản này dùng stack thay cho
đệ quy, vì một đảo lớn có thể làm Python vượt giới hạn đệ quy (mặc định 1000).

### 994. Rotting Oranges

Đề (tóm tắt): mỗi phút, cam hỏng (2) làm hỏng các quả tươi (1) kề nó. Bao nhiêu phút thì hỏng hết, hoặc -1 nếu không thể?
Đề gốc: @@lc 994

Mọi quả hỏng lan **cùng lúc**, nên đây là BFS nhiều nguồn: thời gian hỏng của một quả là khoảng cách tới quả hỏng gần nhất.

@@func solutions.py oranges_rotting

- Đếm số quả tươi trước, để cuối cùng biết có quả nào không tới được.
- `minutes` lấy từ phần tử cuối cùng ra khỏi hàng đợi, tức quả hỏng muộn nhất.
- Hàm chép lưới trước khi sửa, để không làm hỏng dữ liệu của nơi gọi.

## Cùng làm (We Do): 695. Max Area of Island

Đề (tóm tắt): diện tích đảo lớn nhất. Đề gốc: @@lc 695

```python
def area(row, col):
    if grid[row][col] == 0 or ____:
        return ____
    ____
    return ____ + sum(area(r, c) for r, c in neighbors(grid, row, col))
```

Gợi ý: phải đánh dấu ô hiện tại **trước** khi gọi đệ quy sang ô kề. Vì sao?

Đáp án:

@@func solutions.py max_area_of_island

## Tự làm (You Do)

1. **130. Surrounded Regions** (@@lc 130): lật các vùng `O` bị `X` bao kín. Vùng nào **không** bị bao kín? Xuất phát từ đó.
2. **417. Pacific Atlantic Water Flow** (@@lc 417): nước chảy từ cao xuống thấp hoặc ngang. Ô nào chảy được ra cả hai
   biển? Đi ngược từ mỗi biển lên cao.
3. **286. Walls and Gates** (Premium, @@lc 286): điền vào mỗi phòng khoảng cách tới cổng gần nhất.
4. **133. Clone Graph** (@@lc 133): sao chép đồ thị vô hướng. `dict` vừa là bản đồ gốc sang bản sao, vừa là gì?

Lời giải:

@@func solutions.py capture_surrounded,pacific_atlantic,walls_and_gates,clone_graph

Ở bài 4, `copies` còn là tập "đã thăm". Bản sao phải được ghi vào `copies` **trước khi** đi sang đỉnh kề, nếu không hai đỉnh
kề nhau sẽ gọi nhau mãi.

# Khác ở Java và Node.js

**Java**: `Set<int[]>` không dùng được làm tập đã thăm, vì mảng so theo địa chỉ. Dùng `boolean[][] seen`, hoặc mã hóa ô
thành `row * cols + col`. Hàng đợi là `ArrayDeque<int[]>`.

**Node.js**: `Set` chứa mảng `[r, c]` mắc đúng lỗi đó. Dùng số `row * cols + col` làm khóa. `queue.shift()` chậm với hàng
đợi lớn; dùng một chỉ số `head` chạy dọc mảng.

# Lỗi hay gặp

@@out misconceptions.py

1. **Đánh dấu khi lấy ra thay vì khi đưa vào.** Hai ô cùng kề một ô chưa thăm sẽ đều đưa nó vào hàng đợi. Lưới 8×8 đã phình
   ra như trên, và số lần đưa vào tăng rất nhanh theo kích thước.
2. **Dùng DFS để tìm đường ngắn nhất.** DFS tới đích bằng đường đầu tiên nó thấy, có thể rất vòng. Cần ngắn nhất thì dùng BFS.
3. **Tạo lưới bằng `[[0] * cols] * rows`.** Mọi hàng là cùng một `list`, sửa một ô là sửa cả cột. Viết
   `[[0] * cols for _ in range(rows)]`.

# Tóm tắt

- Lưới là đồ thị; hàm `neighbors` che đi việc kiểm tra biên.
- Luôn có tập đã thăm, và đánh dấu ngay khi đưa vào hàng đợi.
- BFS cho đường ít bước nhất khi mọi bước có giá bằng nhau.
- Khoảng cách tới nguồn gần nhất: đưa mọi nguồn vào hàng đợi từ đầu.
- Nhiều điểm xuất phát, ít đích: đi ngược từ đích.

Bài tiếp theo: `040-graphs-topo-union-find`, sắp thứ tự công việc và gộp các nhóm liên thông.
=====QUIZ
# Quiz: Duyệt đồ thị

Trả lời mà không mở lại bài.

1. Duyệt cây không cần tập đã thăm, vì sao duyệt đồ thị thì cần?
2. Vì sao BFS cho đường ngắn nhất còn DFS thì không? Điều kiện về "giá" của mỗi bước là gì?
3. Đánh dấu khi đưa vào và khi lấy ra khác nhau thế nào? Kết quả có sai không?
4. Lưới có 1000 cổng. Tính khoảng cách từ mỗi ô tới cổng gần nhất bằng mấy lần BFS?
5. Bài Surrounded Regions: vì sao xuất phát từ biên dễ hơn xuất phát từ từng vùng?
6. Trong `clone_graph`, chuyển dòng ghi vào `copies` xuống sau khi sao chép các đỉnh kề thì sao?
7. `grid = [[0] * 3] * 3; grid[1][2] = 7; print(grid)`. Kết quả là gì?
8. Rotting Oranges trả về gì khi không có quả tươi nào? Vì sao không phải -1?

<details><summary>Đáp án gợi ý</summary>

1. Cây không có đường quay lại nút cũ. Đồ thị có vòng, nên không nhớ thì lặp mãi.
2. BFS thăm theo thứ tự số bước tăng dần. Chỉ đúng khi mọi bước có giá như nhau.
3. Khi lấy ra: một đỉnh có thể nằm trong hàng đợi nhiều lần. Kết quả thường vẫn đúng nhưng tốn thời gian và bộ nhớ hơn nhiều.
4. Một lần: đưa cả 1000 cổng vào hàng đợi từ đầu.
5. Vùng chạm biên chắc chắn an toàn; mọi vùng còn lại bị lật. Đi từ từng vùng thì phải đi hết mới biết nó có chạm biên không.
6. Hai đỉnh kề nhau gọi lẫn nhau mãi: `RecursionError`.
7. `[[0, 0, 7], [0, 0, 7], [0, 0, 7]]`.
8. 0: không có quả nào cần hỏng thêm.

</details>
