title: Danh sách liên kết nâng cao: nút giả, hai nhịp, và LRU cache
+ https://docs.python.org/3/library/collections.html#collections.OrderedDict

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng nút giả để khỏi viết riêng trường hợp xóa hay thêm ở đầu danh sách.
2. Tìm vị trí từ cuối và điểm giữa trong một lượt duyệt.
3. Tách bài khó thành các thao tác nhỏ đã biết: cắt, đảo, trộn.
4. Cài LRU cache với `get` và `put` đều O(1), giải thích vì sao cần cả bảng băm lẫn danh sách đôi.

# Giải thích

Bài 023 đảo, nối và phát hiện vòng. Các bài Medium ghép những thao tác đó lại, và phần lớn lỗi đến từ hai
nguồn: trường hợp đặc biệt ở đầu danh sách, và mất dấu một nút khi đổi `next`.

## Nút giả

**Nút giả** (dummy node) đứng trước nút đầu tiên. Nhờ nó, nút nào cũng có nút đứng trước, kể cả nút đầu, nên
xóa nút đầu giống hệt xóa nút giữa. Cuối cùng trả về `dummy.next`.

## Hai con trỏ lệch nhịp

- Cách nhau đúng `n` bước: khi con trước tới cuối thì con sau ở vị trí thứ `n` từ cuối.
- Con nhanh đi gấp đôi con chậm: khi con nhanh tới cuối thì con chậm ở giữa.

## Hai cấu trúc bù cho nhau

Bảng băm tìm nhanh nhưng không nhớ thứ tự sử dụng. Danh sách liên kết đôi giữ thứ tự và gỡ một nút ra trong
O(1), nhưng tìm thì chậm. Để bảng băm trỏ thẳng **vào nút**, ta có cả hai.

# Ví dụ

## Ví dụ mẫu (I Do)

### 19. Remove Nth Node From End of List

Đề (tóm tắt): xóa nút thứ `n` tính từ cuối, chỉ duyệt một lượt. Đề gốc: @@lc 19

@@func solutions.py remove_nth_from_end

`follow` dừng ở nút **đứng trước** nút cần xóa, vì muốn xóa phải sửa `next` của nút trước. Khi phải xóa nút
đầu, nút trước đó chính là `dummy`. Thời gian O(n), bộ nhớ O(1).

### 146. LRU Cache

Đề (tóm tắt): bộ nhớ đệm có sức chứa cố định. Đầy thì bỏ mục **lâu nhất chưa dùng**. Cả đọc và ghi đều O(1).
Đề gốc: @@lc 146

@@func solutions.py _Entry,LRUCache

Cách nghĩ:

- Danh sách là một **vòng tròn** qua nút giả `_root`: `_root.next` là mục cũ nhất, `_root.prev` là mục mới
  nhất. Vì là vòng tròn nên không có `None`, và không có trường hợp danh sách rỗng phải xử lý riêng.
- Mỗi nút lưu cả `key`. Khi bỏ mục cũ nhất, ta đang cầm **nút**, và cần `key` để xóa nó khỏi bảng băm.
- `get` cũng là "sử dụng", nên nó đưa mục về vị trí mới nhất.

Trong Python thực tế, `OrderedDict` có sẵn `move_to_end` và `popitem(last=False)`; `test_solutions.py` dùng
nó để đối chiếu với bản tự cài qua 2000 thao tác ngẫu nhiên.

## Cùng làm (We Do): 143. Reorder List

Đề (tóm tắt): đổi `1 → 2 → 3 → 4 → 5` thành `1 → 5 → 2 → 4 → 3`. Đề gốc: @@lc 143

Tách thành ba việc đã biết, rồi điền chỗ trống:

```python
# 1. Find the middle
slow = fast = head
while fast.next and fast.next.next:
    slow, fast = ____, ____

# 2. Cut, then reverse the second half
second = slow.next
slow.next = ____

# 3. Merge: take one node from each half in turn
```

Gợi ý: nếu không cắt ở bước 2 thì nửa đầu còn dính với nửa sau.

Đáp án:

@@func solutions.py reorder_list

Các phép gán nhiều vế trong Python tính hết **vế phải** trước, rồi gán từ trái sang. Vì vậy
`first.next, first = second, first.next` dùng `first.next` cũ, và gán vào `first.next` trước khi `first` đổi.

## Tự làm (You Do)

1. **2. Add Two Numbers** (@@lc 2): hai số lưu ngược chữ số, tính tổng. Điều kiện lặp cần gì để `999 + 1`
   không thiếu chữ số đầu?
2. **138. Copy List with Random Pointer** (@@lc 138): sao chép danh sách có thêm con trỏ `random`. Gợi ý:
   `dict` từ nút gốc sang nút bản sao.
3. **287. Find the Duplicate Number** (@@lc 287): `n + 1` số trong khoảng 1 tới `n`, đúng một giá trị bị lặp.
   Không sửa mảng, bộ nhớ O(1). Gợi ý: coi `i → nums[i]` là con trỏ `next`; giá trị lặp là chỗ hai mũi tên
   cùng trỏ vào, tức cửa vào của vòng.

Lời giải:

@@func solutions.py add_two_numbers,copy_random_list,find_duplicate

Bài 3 dùng lại thuật toán rùa và thỏ của bài 023. Sau lần gặp đầu tiên, đưa một con trỏ về điểm xuất phát rồi
cho cả hai đi từng bước; chúng gặp nhau ở cửa vào vòng.

# Khác ở Java và Node.js

**Java**: `LinkedHashMap` tạo với `accessOrder = true` và ghi đè `removeEldestEntry` là thành LRU cache. Gán
nhiều vế không có trong Java, nên phải lưu `next` vào biến tạm trước khi sửa.

**Node.js**: `Map` nhớ thứ tự **chèn**. Làm LRU bằng cách `delete` rồi `set` lại mỗi khi đọc; mục cũ nhất là
`map.keys().next().value`.

# Lỗi hay gặp

@@out misconceptions.py

1. **Không có nút giả** (`remove_nth_without_dummy`): xóa nút đầu của danh sách 3 phần tử thì `lead` đã là
   `None` trước vòng `while`.
2. **Quên cắt danh sách** (`split_without_cut`): nửa đầu vẫn in ra cả bốn phần tử. Trộn tiếp hai nửa này sẽ
   tạo ra vòng, và chương trình in mãi không dừng.
3. **LRU quên cập nhật thứ tự ở `get`.** Cache khi đó bỏ mục **ghi** lâu nhất, dù nó vừa được đọc. Test chỉ
   có `put` sẽ không phát hiện.

# Tóm tắt

- Nút giả xóa bỏ trường hợp đặc biệt ở đầu danh sách.
- Hai con trỏ lệch nhịp cho vị trí từ cuối và điểm giữa trong một lượt.
- Bài khó thường là cắt, đảo, trộn ghép lại; viết từng bước riêng.
- LRU: bảng băm trỏ tới nút, danh sách đôi giữ thứ tự sử dụng.

Bài tiếp theo: `035-trees-bfs-and-bst`, duyệt cây theo tầng và tận dụng thứ tự của BST.
=====QUIZ
# Quiz: Danh sách liên kết nâng cao

Trả lời mà không mở lại bài.

1. Nút giả giải quyết vấn đề gì? Vì sao trả về `dummy.next` chứ không phải `head`?
2. Muốn xóa nút thứ `n` từ cuối, con trỏ sau phải dừng ở đâu? Vì sao không phải ở chính nút đó?
3. Kể ba bước của Reorder List.
4. Vì sao LRU cache cần danh sách liên kết **đôi**, không phải đơn?
5. Vì sao mỗi nút trong LRU phải lưu cả `key`?
6. LRU sức chứa 2: `put(1)`, `put(2)`, `get(1)`, `put(3)`. Mục nào bị bỏ?
7. Điều kiện `while a or b` (thiếu `carry`) cho kết quả gì với `5 + 5`?
8. Trong bài 287, vì sao dãy `0, nums[0], nums[nums[0]], ...` chắc chắn có vòng?

<details><summary>Đáp án gợi ý</summary>

1. Nút đầu cũng có nút đứng trước nên không phải xử lý riêng. `head` có thể đã bị xóa.
2. Ở nút ngay trước nút cần xóa, vì phải sửa `next` của nút trước.
3. Tìm giữa rồi cắt, đảo nửa sau, trộn xen kẽ.
4. Gỡ một nút trong O(1) cần biết nút trước nó. Danh sách đơn phải duyệt để tìm.
5. Khi bỏ nút cũ nhất phải xóa khóa của nó khỏi bảng băm.
6. Mục 2, vì mục 1 vừa được đọc. Sai hay gặp: mục 1.
7. `0` thay vì `10`: mất chữ số nhớ cuối cùng.
8. Có hữu hạn chỉ số và mỗi bước luôn đi tiếp được, nên phải quay lại một chỉ số đã gặp. Không giá trị nào
   bằng 0 nên không quay về điểm xuất phát.

</details>
