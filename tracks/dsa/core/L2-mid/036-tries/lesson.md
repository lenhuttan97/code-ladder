---
title: "Trie: cây tiền tố"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/024-trees-dfs
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/implement-trie-prefix-tree/
  - https://leetcode.com/problems/design-add-and-search-words-data-structure/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ trie chứa vài từ và chỉ ra phần tiền tố dùng chung.
2. Cài `insert`, `search`, `starts_with` với thời gian phụ thuộc độ dài từ, không phụ thuộc số từ.
3. Giải thích vì sao mỗi nút cần cờ "kết thúc từ".
4. Tìm từ có ký tự đại diện bằng cách rẽ nhánh trên trie.

# Giải thích

Bài 024 làm việc với cây nhị phân. **Trie** là cây mà mỗi **cạnh** ứng với một chữ cái, và đường đi từ gốc
tới một nút đọc lên thành một tiền tố.

Trie chứa `ba`, `ban`, `bat`, `me`:

```text
gốc
├─ b ─ a*
│      ├─ n*
│      └─ t*
└─ m ─ e*
```

Dấu `*` đánh dấu nút là chỗ kết thúc của một từ. `ban` và `bat` dùng chung `b`, `a`.

## Vì sao không dùng `set`

`set` trả lời "có từ này không?" rất nhanh. Nhưng câu hỏi "có từ nào **bắt đầu bằng** `ba` không?" buộc nó
duyệt mọi từ. Trie chỉ đi theo `b`, `a` rồi dừng: chi phí theo độ dài tiền tố, dù có một triệu từ.

| | `set` | Trie |
|---|---|---|
| tìm đúng từ dài `m` | O(m) trung bình | O(m) |
| có từ nào mang tiền tố dài `m` | O(tổng số từ) | O(m) |
| bộ nhớ | gọn hơn | nhiều nút, mỗi nút một `dict` |

Vì tốn bộ nhớ, chỉ dùng trie khi câu hỏi liên quan tới **tiền tố** hoặc so khớp từng ký tự.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): 208. Implement Trie

Đề (tóm tắt): cài `insert`, `search` (đúng từ) và `startsWith` (tiền tố). Đề gốc: https://leetcode.com/problems/implement-trie-prefix-tree/

```python
class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        self._root = TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None

    def suggest(self, prefix: str, limit: int = 3) -> list[str]:
        """Exercise 1: up to limit words with this prefix, in alphabetical order."""
        found: list[str] = []

        def visit(node: TrieNode, word: str) -> None:
            if len(found) == limit:
                return
            if node.is_word:
                found.append(word)
            for char in sorted(node.children):
                visit(node.children[char], word + char)

        start = self._find(prefix)
        if start:
            visit(start, prefix)
        return found

    def _find(self, prefix: str) -> TrieNode | None:
        node = self._root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return None
        return node
```

Cách nghĩ:

- `search` và `starts_with` đi cùng một đường, chỉ khác câu hỏi ở cuối. Phần chung nằm trong `_find`.
- `setdefault` lấy nút con nếu có, tạo mới nếu chưa. Nó tạo sẵn một `TrieNode()` kể cả khi không dùng tới,
  chấp nhận được ở quy mô này.
- `is_word` phân biệt "có từ này" với "có đường đi này". `suggest` là lời giải của bài tập 1 bên dưới.

## Cùng làm (We Do): 211. Design Add and Search Words

Đề (tóm tắt): như trên, nhưng mẫu tìm có thể chứa dấu `.` khớp với **bất kỳ** chữ nào. Đề gốc: https://leetcode.com/problems/design-add-and-search-words-data-structure/

Gặp chữ thường thì chỉ có một đường. Gặp `.` thì phải thử mọi nhánh con:

```python
def matches(node, i):
    if i == len(pattern):
        return ____
    if pattern[i] == ".":
        return ____(matches(child, ____) for child in ____)
    child = node.children.get(pattern[i])
    return child is not None and ____
```

Gợi ý: hết mẫu mà chưa đứng ở cuối một từ thì có tính là khớp không?

Đáp án:

```python
class WordDictionary:
    def __init__(self) -> None:
        self._root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self._root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def search(self, pattern: str) -> bool:
        def matches(node: TrieNode, i: int) -> bool:
            if i == len(pattern):
                return node.is_word
            if pattern[i] == ".":
                return any(matches(child, i + 1) for child in node.children.values())
            child = node.children.get(pattern[i])
            return child is not None and matches(child, i + 1)

        return matches(self._root, 0)
```

Mẫu không có `.` tốn O(m). Mẫu toàn dấu `.` có thể phải thăm cả trie.

## Tự làm (You Do)

1. Thêm `suggest(prefix, limit)` vào `Trie`: gợi ý tối đa `limit` từ có tiền tố cho trước, theo thứ tự chữ
   cái. Lời giải nằm trong lớp `Trie` ở trên; hãy che nó đi khi làm.
2. `shortest_root(roots, word)`: thay `word` bằng tiền tố **ngắn nhất** của nó có trong `roots`, hoặc giữ
   nguyên nếu không có. Khi nào được dừng sớm?
3. Vẽ trie của `an`, `anh`, `ăn`. Nó có mấy nút, không tính gốc?

Lời giải bài 2:

```python
def shortest_root(roots: list[str], word: str) -> str:
    """Exercise 2: replace word by its shortest prefix found in roots."""
    trie = TrieNode()
    for root in roots:
        node = trie
        for char in root:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True
    node = trie
    for i, char in enumerate(word):
        node = node.children.get(char)
        if node is None:
            return word
        if node.is_word:
            return word[:i + 1]
    return word
```

Bài 3: năm nút, vì `a` và `ă` là hai ký tự khác nhau: `a-n-h` và `ă-n`. Nếu muốn người dùng gõ không dấu vẫn
tìm ra, phải bỏ dấu **trước khi** thêm và trước khi tìm.

# Khác ở Java và Node.js

**Java**: khi chỉ có chữ `a` tới `z`, dùng `TrieNode[] children = new TrieNode[26]` thay cho `HashMap`, nhanh
hơn nhưng tốn chỗ cho ô trống. Với tiếng Việt, `charAt` trả về từng đơn vị UTF-16; ký tự có dấu ở dạng tổ hợp
chiếm nhiều đơn vị, nên cần `Normalizer.normalize(s, NFC)` trước.

**Node.js**: dùng `Map` cho `children`. Object thường có sẵn các khóa kế thừa như `constructor`, dễ gây nhầm khi
kiểm tra bằng `in`. Chuẩn hóa bằng `s.normalize('NFC')`.

# Lỗi hay gặp

```
search ban: False | starts_with ban: True
search without is_word: True
shared default: {'a': [1], 'b': [1]}
```

1. **Quên cờ `is_word`** (`search_without_flag`): trie chỉ có `banana`, nhưng tìm `ban` lại trả về `True`.
2. **Quên đặt cờ khi từ mới là tiền tố của từ cũ.** Thêm `banana` rồi thêm `ban` không tạo nút nào mới. Nếu
   chỉ đặt cờ lúc tạo nút thì `ban` bị bỏ sót.
3. **Dùng chung một đối tượng mặc định**: dòng cuối cho thấy hai khóa trỏ vào cùng một `list`. Trong trie, lỗi
   tương tự là khai báo `children = {}` ở mức lớp, khiến mọi nút dùng chung một `dict`. Phải tạo trong
   `__init__`.

# Tóm tắt

- Mỗi cạnh là một ký tự, mỗi nút là một tiền tố.
- `insert`, `search`, `starts_with` đều O(m) theo độ dài từ.
- Cờ kết thúc từ phân biệt từ thật với tiền tố.
- Ký tự đại diện làm việc tìm rẽ ra mọi nhánh con.
- Không cần tiền tố thì `set` gọn hơn.

Bài tiếp theo: `037-heap-ii`, luôn lấy được phần tử lớn nhất trong khi dữ liệu thay đổi.
