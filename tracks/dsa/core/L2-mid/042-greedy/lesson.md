---
title: "Tham lam: chọn tốt nhất trước mắt, và chứng minh vì sao đúng"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L2-mid/041-dp-1d
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/maximum-subarray/
  - https://leetcode.com/problems/jump-game/
  - https://leetcode.com/problems/jump-game-ii/
  - https://leetcode.com/problems/gas-station/
  - https://leetcode.com/problems/hand-of-straights/
  - https://leetcode.com/problems/merge-triplets-to-form-target-triplet/
  - https://leetcode.com/problems/partition-labels/
  - https://leetcode.com/problems/valid-parenthesis-string/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt tham lam với quy hoạch động qua số phương án phải nhớ.
2. Chứng minh một lựa chọn tham lam bằng lập luận "đổi chỗ" hoặc "loại trừ".
3. Tìm phản ví dụ nhỏ để bác bỏ một ý tưởng tham lam sai.
4. Giải các bài nhảy, trạm xăng và chia đoạn trong O(n).

# Giải thích

Bài 041 thử **mọi** lựa chọn cuối cùng rồi giữ lại kết quả tốt nhất cho từng ô. **Tham lam** chỉ đi theo **một** lựa chọn ở mỗi
bước và không bao giờ quay lại. Nhờ vậy nó nhanh và ngắn. Nhưng nó sai rất dễ, như bài đồng xu ở 041 đã cho thấy.

## Khi nào tham lam đúng?

Phải chỉ ra được một trong hai điều:

- **Đổi chỗ**: lấy một lời giải tối ưu bất kỳ, thay lựa chọn đầu của nó bằng lựa chọn tham lam, và lời giải không tệ đi.
- **Loại trừ**: những khả năng ta bỏ qua chắc chắn không thể tốt hơn.

Không lập luận được thì làm ngược lại: tìm phản ví dụ bằng tay với 3 tới 5 phần tử, hoặc viết bản vét cạn rồi so trên dữ liệu ngẫu
nhiên. `test_solutions.py` làm đúng việc đó, và nó phát hiện ý tưởng sai nhanh hơn đọc lại code.

## Hai hình dạng hay gặp

- **Giữ một biên xa nhất**: đi một lượt, luôn nhớ xa nhất có thể tới đâu.
- **Sắp xếp rồi lấy lần lượt**: xử lý phần tử nhỏ nhất hoặc kết thúc sớm nhất trước, vì nó có ít lựa chọn nhất.

# Ví dụ

## Ví dụ mẫu (I Do)

### 53. Maximum Subarray

Đề (tóm tắt): tổng lớn nhất của một đoạn liền nhau, không rỗng. Đề gốc: https://leetcode.com/problems/maximum-subarray/

```python
def max_subarray(nums: list[int]) -> int:
    best = ending_here = nums[0]
    for value in nums[1:]:
        ending_here = max(value, ending_here + value)
        best = max(best, ending_here)
    return best
```

Tại mỗi số có hai lựa chọn: nối vào đoạn đang có, hoặc bắt đầu lại từ số này. Nếu tổng đang có là âm thì nối vào chỉ làm kém đi, dù
sau đó có gì, nên bỏ nó là an toàn. Đó là lập luận loại trừ. Cách nhìn khác: đây là quy hoạch động với ô "kết thúc tại i" và một biến.

### 45. Jump Game II

Đề (tóm tắt): đứng ở `i` thì nhảy được tối đa `nums[i]` bước. Số lần nhảy ít nhất để tới cuối? Đề gốc: https://leetcode.com/problems/jump-game-ii/

Coi các vị trí tới được bằng `k` lần nhảy là một đoạn liền nhau. Trong đoạn đó, vị trí nào vươn **xa nhất** quyết định đoạn `k + 1`.

```python
def min_jumps(nums: list[int]) -> int:
    """The last index is always reachable."""
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps
```

Theo dõi `[2, 4, 1, 1, 1, 0]`: một lần nhảy tới được chỉ số 1–2, vươn xa nhất tới 5. Hai lần là tới cuối. Ta không cần biết đã nhảy vào ô
nào, chỉ cần biết biên. Vòng lặp dừng trước chỉ số cuối, vì đứng ở đích rồi thì không nhảy nữa.

## Cùng làm (We Do): 55. Jump Game

Đề (tóm tắt): như trên, nhưng chỉ hỏi có tới được cuối không. Đề gốc: https://leetcode.com/problems/jump-game/

```python
farthest = 0
for i, jump in enumerate(nums):
    if ____:
        return False
    farthest = max(farthest, ____)
return True
```

Gợi ý: khi nào thì chính vị trí `i` là không tới được?

Đáp án:

```python
def can_jump(nums: list[int]) -> bool:
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True
```

## Tự làm (You Do)

Với mỗi bài, viết một câu giải thích vì sao lựa chọn của bạn không làm mất đáp án.

1. **134. Gas Station** (https://leetcode.com/problems/gas-station/): đi vòng tròn qua các trạm xăng. Nếu hết xăng giữa trạm `a` và `b`, có nên thử xuất phát từ trạm nào nằm
   giữa chúng không?
2. **846. Hand of Straights** (https://leetcode.com/problems/hand-of-straights/): chia bài thành các nhóm liên tiếp. Lá nhỏ nhất còn lại phải nằm ở vị trí nào trong nhóm của nó?
3. **763. Partition Labels** (https://leetcode.com/problems/partition-labels/): cắt chuỗi thành nhiều đoạn nhất sao cho mỗi chữ chỉ nằm trong một đoạn.
4. **1899. Merge Triplets** (https://leetcode.com/problems/merge-triplets-to-form-target-triplet/): gộp hai bộ ba bằng cách lấy số lớn hơn ở từng vị trí. Bộ nào tuyệt đối không được dùng?
5. **678. Valid Parenthesis String** (https://leetcode.com/problems/valid-parenthesis-string/): `*` là `(`, `)`, hoặc rỗng. Thay vì thử từng cách, nhớ **khoảng** số ngoặc đang mở.

Lời giải:

```python
def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    start = 0
    tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


def is_straight_hand(hand: list[int], group_size: int) -> bool:
    if len(hand) % group_size:
        return False
    counts = Counter(hand)
    for card in sorted(counts):
        amount = counts[card]
        if amount > 0:
            for needed in range(card, card + group_size):
                if counts[needed] < amount:
                    return False
                counts[needed] -= amount
    return True


def partition_labels(s: str) -> list[int]:
    last = {char: i for i, char in enumerate(s)}
    sizes = []
    start = end = 0
    for i, char in enumerate(s):
        end = max(end, last[char])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    matched = set()
    for triplet in triplets:
        if all(value <= goal for value, goal in zip(triplet, target)):
            matched |= {i for i in range(3) if triplet[i] == target[i]}
    return len(matched) == 3


def check_valid_string(s: str) -> bool:
    fewest_open = most_open = 0
    for char in s:
        fewest_open += 1 if char == "(" else -1
        most_open += -1 if char == ")" else 1
        if most_open < 0:
            return False
        fewest_open = max(fewest_open, 0)
    return fewest_open == 0
```

Lập luận cho bài 1: xuất phát từ `a` và tới được trạm giữa `m` với lượng xăng không âm. Xuất phát từ `m` với bình rỗng chỉ có thể ít xăng hơn hoặc
bằng, nên cũng hết xăng trước `b`. Vậy bỏ qua mọi trạm từ `a` tới chỗ hết xăng. Khi tổng xăng đủ cho tổng chi phí, trạm còn lại chắc chắn đi được.

# Khác ở Java và Node.js

**Java**: bài 846 dùng `TreeMap<Integer, Integer>` để vừa đếm vừa có thứ tự. Bài 53 có thể tràn `int` với giá trị rất lớn; dùng `long` khi đề không
bảo đảm.

**Node.js**: `Object.keys` và `Map` không tự sắp theo số; sắp khóa bằng `[...map.keys()].sort((a, b) => a - b)`.

# Lỗi hay gặp

```
start at 0: 0 | correct: -1
longest jump first: 4 | correct: 2
```

1. **Khởi tạo bằng 0 khi mọi số có thể âm** (`max_subarray_starts_at_zero`): trả về 0 dù đoạn không được rỗng. Khởi tạo bằng phần tử đầu tiên.
2. **Luôn nhảy xa nhất** (`jumps_take_longest`): nhảy vào ô xa nhất không bằng nhảy vào ô **vươn** xa nhất. Từ chỉ số 0, nhảy một bước tới ô có 4 thì
   tới đích ngay ở lần sau.
3. **Tin vào vài ví dụ đẹp.** Ý tưởng tham lam sai thường qua được ví dụ trong đề. So với vét cạn trên vài trăm mảng nhỏ ngẫu nhiên trước khi tin.

# Tóm tắt

- Tham lam đi theo một lựa chọn và không quay lại; quy hoạch động nhớ mọi lựa chọn.
- Chỉ dùng tham lam khi có lập luận đổi chỗ hoặc loại trừ.
- "Giữ biên xa nhất" giải được các bài nhảy và chia đoạn.
- Không chắc thì viết bản vét cạn và so trên dữ liệu ngẫu nhiên.

Bài tiếp theo: `043-intervals`, tham lam trên các khoảng thời gian.
