# Quiz: Trie

Trả lời mà không mở lại bài.

1. Vẽ trie của `to`, `tea`, `ten`, đánh dấu nút kết thúc từ. Có mấy nút, không tính gốc?
2. Cho hai câu hỏi: một câu `set` trả lời tốt như trie, một câu trie hơn hẳn.
3. Thêm `cards` rồi tìm `card`. `search` và `starts_with` trả về gì?
4. Vì sao thời gian tìm không phụ thuộc số từ trong trie?
5. Tìm mẫu `..a` trong trie chứa một triệu từ. Vì sao có thể chậm?
6. Đoạn `insert` sau sai khi thêm `an` sau `anh`. Vì sao?

   ```python
   for i, char in enumerate(word):
       if char not in node.children:
           node.children[char] = TrieNode()
           if i == len(word) - 1:
               node.children[char].is_word = True
       node = node.children[char]
   ```

7. Lớp dưới đây khiến mọi nút có cùng các con. Sửa thế nào?

   ```python
   class TrieNode:
       children = {}
       is_word = False
   ```

<details><summary>Đáp án gợi ý</summary>

1. Năm nút: `t`, `o*`, `e`, `a*`, `n*`.
2. "Có từ `mèo` không?" thì `set` là đủ. "Có bao nhiêu từ bắt đầu bằng `mè`?" thì trie hơn.
3. `False`, `True`.
4. Mỗi ký tự của từ đi đúng một cạnh, nên số bước bằng độ dài từ.
5. Hai dấu `.` đầu phải thử mọi nhánh ở hai tầng đầu tiên.
6. Nút của `n` đã tồn tại nên không vào `if`, cờ không được đặt. Đặt cờ **sau** vòng lặp.
7. Tạo trong `__init__`: `self.children = {}` và `self.is_word = False`.

</details>
