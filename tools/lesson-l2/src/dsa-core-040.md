title: Sắp xếp topo và Union-Find
+ https://cp-algorithms.com/graph/topological-sort.html
+ https://cp-algorithms.com/data_structures/disjoint_set_union.html
+ https://docs.python.org/3/library/graphlib.html

# Mục tiêu

Sau bài này, người học làm được:

1. Sắp thứ tự các công việc có phụ thuộc, và phát hiện khi chúng phụ thuộc vòng.
2. Cài Union-Find với `find` và `union`.
3. Chọn giữa sắp topo, Union-Find và DFS theo loại đồ thị và câu hỏi.
4. Kiểm tra một đồ thị vô hướng có phải là cây không.

# Giải thích

Bài 039 trả lời "đi được tới đâu?". Bài này trả lời hai câu khác: "làm việc nào trước?" và "hai thứ này có cùng nhóm
không?".

## Sắp xếp topo: việc nào làm trước

Phụ thuộc là mũi tên **có hướng**: phải học SQL cơ bản rồi mới học index. **Thứ tự topo** là một thứ tự trong đó mọi mũi
tên đều đi từ trước ra sau. Trình cài gói, công cụ build và bảng tính đều cần nó.

Cách tìm (thuật toán Kahn):

1. Đếm số điều kiện còn thiếu của mỗi việc.
2. Việc nào không thiếu gì thì làm được ngay.
3. Làm xong một việc thì trừ 1 cho những việc đang chờ nó. Việc nào về 0 thì sẵn sàng.

Nếu cuối cùng vẫn còn việc chưa làm được, thì chúng đang chờ lẫn nhau: có **chu trình**.

## Union-Find: cùng nhóm hay không

Mỗi nhóm có một người đại diện. `find(x)` trả về đại diện của `x`; `union(a, b)` cho đại diện của nhóm này trỏ sang đại
diện của nhóm kia. Hai phần tử cùng nhóm khi có cùng đại diện.

Hai cải tiến giữ cho đường tới đại diện luôn ngắn:

- gắn nhóm nhỏ vào nhóm lớn;
- khi đi tìm đại diện, cho các phần tử trên đường trỏ lên gần đại diện hơn.

Có cả hai, mỗi thao tác gần như O(1).

## Chọn công cụ

| Tình huống | Công cụ |
|---|---|
| mũi tên có hướng, cần thứ tự hoặc tìm chu trình | sắp topo |
| cạnh vô hướng, thêm dần, hỏi cùng nhóm | Union-Find |
| cạnh có sẵn, chỉ hỏi một lần | DFS hoặc BFS là đủ |

# Ví dụ

## Ví dụ mẫu (I Do)

### 210. Course Schedule II

Đề (tóm tắt): mỗi cặp `[a, b]` nghĩa là phải học `b` trước `a`. Trả về một thứ tự học hết các môn, hoặc rỗng nếu không thể.
Đề gốc: @@lc 210

@@func solutions.py find_order

Chiều của mũi tên là chỗ dễ nhầm. `unlocks[required]` chứa các môn **được mở ra** khi học xong `required`, vì đó là thứ ta
cần tra khi vừa học xong một môn.

Theo dõi 4 môn với `[1, 0], [2, 0], [3, 1], [3, 2]`: thiếu ban đầu `[0, 1, 1, 2]`. Học 0, mở 1 và 2. Học 1, môn 3 còn thiếu 1.
Học 2, môn 3 sẵn sàng. Thứ tự: `[0, 1, 2, 3]`.

Thời gian O(V + E): mỗi môn và mỗi phụ thuộc được xét một lần. Bài **207. Course Schedule** (@@lc 207) chỉ hỏi có học hết
được không:

@@func solutions.py can_finish

### 684. Redundant Connection

Đề (tóm tắt): một cây bị thêm một cạnh thừa. Tìm cạnh có thể bỏ; nhiều đáp án thì chọn cạnh đứng sau cùng trong danh sách.
Đề gốc: @@lc 684

Thêm từng cạnh. Nếu hai đầu **đã cùng nhóm** từ trước, cạnh mới tạo thành vòng.

@@func solutions.py UnionFind,find_redundant_connection

`union` trả về `False` khi hai bên đã cùng nhóm. Nhờ vậy nơi gọi biết ngay có vòng mà không phải gọi `find` hai lần nữa. Đỉnh đánh
số từ 1 nên tạo thêm một ô.

## Cùng làm (We Do): 323. Number of Connected Components

Đề (tóm tắt, Premium): đếm số cụm liên thông của đồ thị vô hướng `n` đỉnh. Đề gốc: @@lc 323

```python
def count_components(n, edges):
    groups = UnionFind(____)
    for a, b in edges:
        ____
    return ____
```

Gợi ý: ban đầu có `n` nhóm. Mỗi lần gộp **thành công** thì số nhóm thay đổi thế nào?

Đáp án:

@@func solutions.py count_components

## Tự làm (You Do)

1. **261. Graph Valid Tree** (Premium, @@lc 261): đồ thị vô hướng này có phải là cây không? Cây có `n` đỉnh thì có mấy cạnh?
2. Sửa `find_order` để khi có nhiều môn cùng sẵn sàng thì học môn có số nhỏ nhất trước.
3. Chạy tay `find_order(3, [[0, 1], [1, 2], [2, 0]])`. `ready` ban đầu chứa gì?

Lời giải bài 1:

@@func solutions.py valid_tree

Đủ `n - 1` cạnh **và** liên thông là thành cây. Thiếu một trong hai điều kiện đều sai: một vòng 3 đỉnh cộng một đỉnh rời có đúng 3
cạnh cho 4 đỉnh nhưng không phải cây. Bài 2: thay `deque` bằng heap (bài 037). Bài 3: rỗng, vì môn nào cũng thiếu một điều kiện, nên
trả về `[]`.

# Khác ở Java và Node.js

**Python** có sẵn `graphlib.TopologicalSorter`, ném `CycleError` khi có vòng. Java và Node.js không có trong thư viện chuẩn, phải tự
viết như trên.

**Java**: `List<Integer>[]` gây cảnh báo generic; dùng `List<List<Integer>>`. **Node.js**: `new Array(n).fill([])` cho **mọi ô cùng
một mảng**. Viết `Array.from({ length: n }, () => [])`.

# Lỗi hay gặp

@@out misconceptions.py

1. **Tìm chu trình có hướng bằng một tập đã thăm.** Đồ thị hình thoi (0 cần 1 và 2, cả hai cần 3) không có vòng, nhưng gặp lại đỉnh 3
   nên bị kết luận nhầm. DFS cần phân biệt "đang trên đường đi" với "đã xong"; thuật toán Kahn tránh hẳn vấn đề này.
2. **Gộp phần tử thay vì gộp đại diện.** Gán `parent[0] = 1` rồi `parent[0] = 2` làm mất liên hệ giữa 0 và 1. Phải gọi `find` cho cả hai
   bên trước khi gán.
3. **Dùng Union-Find cho đồ thị có hướng.** Nó không biết chiều mũi tên: `0 → 1`, `0 → 2`, `1 → 2` không có chu trình có hướng nhưng
   vẫn bị báo là vòng.

# Tóm tắt

- Thứ tự topo: lặp lại việc lấy một đỉnh không còn thiếu điều kiện nào.
- Lấy ra ít hơn số đỉnh nghĩa là có chu trình.
- Union-Find trả lời "cùng nhóm không?" gần như O(1), dùng cho cạnh vô hướng.
- Gộp hai đỉnh đã cùng nhóm nghĩa là cạnh đó tạo ra vòng.
- Cây: `n - 1` cạnh và liên thông.

Bài tiếp theo: `041-dp-1d`, lưu lời giải của bài con để không tính lại.
=====QUIZ
# Quiz: Topo và Union-Find

Trả lời mà không mở lại bài.

1. Mô tả thuật toán Kahn bằng ba bước. Làm sao biết có chu trình?
2. Đồ thị nào không có thứ tự topo? Một đồ thị có thể có nhiều thứ tự topo không?
3. Với cặp `[a, b]` nghĩa là "học b trước a", mũi tên trong danh sách `unlocks` đi từ đâu tới đâu?
4. `find` và `union` làm gì? Vì sao `union` phải gọi `find` trước?
5. Thêm các cạnh 1-2, 3-4, 2-3, 1-4 theo thứ tự. Cạnh nào tạo ra vòng?
6. Đồ thị vô hướng 5 đỉnh, 4 cạnh. Có chắc là cây không?
7. Vì sao "gặp lại đỉnh đã thăm" chưa đủ để kết luận có chu trình trong đồ thị có hướng?
8. Danh sách bạn bè được thêm liên tục, và cần trả lời nhanh "hai người này có quen nhau qua ai đó không?". Dùng gì?

<details><summary>Đáp án gợi ý</summary>

1. Đếm điều kiện thiếu; lấy các đỉnh thiếu 0; trừ 1 cho đỉnh phụ thuộc và lấy tiếp. Lấy được ít hơn tổng số đỉnh là có chu trình.
2. Đồ thị có chu trình. Có, khi nhiều đỉnh cùng sẵn sàng.
3. Từ `b` tới `a`.
4. `find` trả về đại diện của nhóm, `union` gộp hai nhóm. Phải nối đại diện với đại diện, nếu không sẽ làm đứt nhóm cũ.
5. 1-4: khi đó 1, 2, 3, 4 đã cùng nhóm.
6. Không: còn phải liên thông. Một vòng 4 đỉnh cộng một đỉnh rời cũng có 4 cạnh.
7. Hai đường khác nhau có thể cùng dẫn tới một đỉnh mà không có vòng (hình thoi).
8. Union-Find.

</details>
