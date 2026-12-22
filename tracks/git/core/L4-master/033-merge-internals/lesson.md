---
title: ""Bên trong merge: ba bản, một quy tắc""
track: git/core
level: L4
prereqs:
  - tracks/git/core/L1-junior/010-merge-conflicts
  - tracks/git/core/L4-master/031-object-model
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/merge-strategies
  - https://git-scm.com/docs/git-merge-tree
  - https://git-scm.com/docs/git-merge-base
  - https://git-scm.com/docs/git-merge  # stages in the index, conflictStyle
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tìm merge base và giải thích vì sao cần nó.
2. Dự đoán kết quả merge của từng dòng bằng một quy tắc.
3. Đọc ba phiên bản của file xung đột từ index.
4. Nêu hai tình huống merge "thành công" mà kết quả vẫn sai.

# Giải thích

Bài 010 dạy cách sửa xung đột. Bài này trả lời câu trước đó: làm sao Git biết chỗ nào tự ghép được, chỗ nào phải hỏi bạn?

## Hai bản là không đủ

`main` có dòng `tea 10`, `feature` có dòng `tea 12`. Ai đã sửa? Chỉ nhìn hai bản thì không biết. Cần bản thứ ba: tổ tiên chung gần nhất của hai nhánh, gọi là **merge base**.

## Một quy tắc

Với mỗi chỗ, so cả hai bên với gốc:

- Chỉ một bên đổi: lấy bên đổi.
- Cả hai đổi giống nhau: lấy thay đổi đó.
- Cả hai đổi khác nhau: **xung đột**.

Đây là **merge ba chiều** (three-way merge). Git áp dụng quy tắc cho danh sách file trước, rồi cho từng đoạn bên trong những file cả hai bên cùng sửa.

## Chiến lược `ort`

`ort` là chiến lược mặc định khi merge hai nhánh. Nó thêm hai việc quanh quy tắc trên: nhận ra file đổi tên, và xử lý trường hợp có nhiều merge base. Nó làm trong bộ nhớ, chưa đụng tới thư mục làm việc cho tới khi có kết quả.

# Ví dụ

## Ví dụ mẫu (I Do): hai người sửa hai dòng

`three_way.sh`:

```bash
source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10\nmilk 15\ncoffee 20\ncake 30\njuice 25'
git switch -q -c feature
save "raise tea" menu.txt 'tea 12\nmilk 15\ncoffee 20\ncake 30\njuice 25'
git switch -q main
save "raise juice" menu.txt 'tea 10\nmilk 15\ncoffee 20\ncake 30\njuice 28'

base=$(git merge-base main feature)
echo "base: $(git log -1 --format=%s "$base")"
paste <(git show "$base":menu.txt) <(git show main:menu.txt) <(git show feature:menu.txt)
run git merge feature -m "merge feature"
run cat menu.txt
run git log --oneline --graph
```

```
base: base
tea 10	tea 10	tea 12
milk 15	milk 15	milk 15
coffee 20	coffee 20	coffee 20
cake 30	cake 30	cake 30
juice 25	juice 28	juice 25
$ git merge feature -m 'merge feature'
Auto-merging menu.txt
Merge made by the 'ort' strategy.
 menu.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
$ cat menu.txt
tea 12
milk 15
coffee 20
cake 30
juice 28
$ git log --oneline --graph
*   8674779 merge feature
|\  
| * 8ba33a5 raise tea
* | d113de1 raise juice
|/  
* 2612a0a base
```

Ba cột là gốc, `main`, `feature`. Đi từng dòng:

1. `tea`: `main` giống gốc, `feature` đổi thành 12. Lấy 12.
2. `milk`, `coffee`, `cake`: không ai đổi.
3. `juice`: `feature` giống gốc, `main` đổi thành 28. Lấy 28.

Commit merge có hai cha. Lần merge sau, Git tìm được merge base mới hơn nhờ hai đường nối đó.

Quy tắc viết bằng Python, áp dụng cho cả file (`merge3.py`):

```python
CONFLICT = object()


def merge_value(base, ours, theirs):
    """The whole idea of a three-way merge, for one value."""
    if ours == theirs:
        return ours
    if ours == base:
        return theirs
    if theirs == base:
        return ours
    return CONFLICT


def merge_files(base, ours, theirs):
    """Each side is {path: content}. A missing path means the file does not exist."""
    merged, conflicts = {}, []
    for path in sorted(base.keys() | ours.keys() | theirs.keys()):
        value = merge_value(base.get(path), ours.get(path), theirs.get(path))
        if value is CONFLICT:
            conflicts.append(path)
        elif value is not None:
            merged[path] = value
    return merged, conflicts
```

`demo.py`:

```python
from merge3 import merge_files

base = {"menu": "tea", "hours": "8-17", "old": "x", "phone": "1"}
ours = {"menu": "tea, milk", "hours": "8-17", "phone": "2"}
theirs = {"menu": "tea", "hours": "8-18", "old": "x", "phone": "3", "map": "new"}

merged, conflicts = merge_files(base, ours, theirs)
print("merged:   ", merged)
print("conflicts:", conflicts)
```

```
merged:    {'hours': '8-18', 'map': 'new', 'menu': 'tea, milk'}
conflicts: ['phone']
```

`old` bị `ours` xóa, `theirs` để nguyên, nên việc xóa thắng. `phone` bị hai bên đổi khác nhau nên xung đột.

## Khi xung đột, index giữ cả ba bản

`stages.sh`:

```bash
source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10'
git switch -q -c feature
save "12" menu.txt 'tea 12'
git switch -q main
save "15" menu.txt 'tea 15'
git config merge.conflictStyle zdiff3
run git merge feature
run git ls-files --stage
echo "1 base:   $(git show :1:menu.txt)"
echo "2 ours:   $(git show :2:menu.txt)"
echo "3 theirs: $(git show :3:menu.txt)"
run cat menu.txt
```

```
$ git merge feature
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git ls-files --stage
100644 fef0cfbdb84b9a75ab5954984012f560e64007ed 1	menu.txt
100644 6cf3b2b054f7977065a4d5cd038c525d3d047be5 2	menu.txt
100644 da60df10422463866ce65ff5cebfb01964051f3f 3	menu.txt
1 base:   tea 10
2 ours:   tea 15
3 theirs: tea 12
$ cat menu.txt
<<<<<<< HEAD
tea 15
||||||| 9645cb9
tea 10
=======
tea 12
>>>>>>> feature
```

Bài 032 nói mỗi đường dẫn có một bản trong index. Lúc xung đột, có tới ba: số 1 là gốc, 2 là bên mình, 3 là bên kia. `git add` xóa cả ba và đặt lại một bản số 0, nên nó có nghĩa "đã giải quyết xong".

`zdiff3` cho hiện cả bản gốc giữa hai dấu `|||||||` và `=======`. Thấy gốc là 10 thì biết cả hai cùng tăng giá, dễ quyết định hơn nhiều.

## Thử merge mà không đụng gì

`dry_run.sh` dùng `git merge-tree`, lệnh tính kết quả merge mà không đổi file, index hay nhánh:

```bash
source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10'
git switch -q -c clean
save "add hours" hours.txt '8-17'
git switch -q -c clash main
save "12" menu.txt 'tea 12'
git switch -q main
save "15" menu.txt 'tea 15'
for branch in clean clash; do
    if git merge-tree --write-tree --name-only main "$branch" > ../result; then echo "$branch: merges cleanly"
    else echo "$branch: conflict in $(sed -n 2p ../result)"; fi
done
run git status --short
```

```
clean: merges cleanly
clash: conflict in menu.txt
$ git status --short
```

Máy chủ có thể dùng cách này để biết một pull request còn merge được không.

## Cùng làm (We Do): điền kết quả

| Dòng | Gốc | main | feature | Kết quả |
|---|---|---|---|---|
| 1 | a | a | b | ____ |
| 2 | a | b | b | ____ |
| 3 | a | b | c | ____ |
| 4 | a | (xóa) | a | ____ |
| 5 | a | (xóa) | b | ____ |

Đáp án: b; b; xung đột; xóa; xung đột (một bên xóa, một bên sửa).

Các dòng ở đây được coi là cách xa nhau. Trong file thật, hai thay đổi nằm sát nhau sẽ bị gộp vào cùng một đoạn và báo xung đột, dù ở hai dòng khác nhau.

## Tự làm (You Do)

1. Trong một repo của bạn, chạy `git merge-base main <nhánh>` rồi `git diff $(git merge-base main <nhánh>) <nhánh>`. So với `git diff main...<nhánh>`.
2. Thêm test cho `merge_files`: hai bên cùng thêm một file mới với nội dung khác nhau.
3. Hai nhánh merge chéo lẫn nhau. Có mấy merge base? Dựng lại bằng script.

Lời giải: (1) Hai lệnh cho cùng kết quả; ba dấu chấm nghĩa là "so với merge base", và pull request hiển thị theo kiểu này. (2) Gốc là `None`, hai bên khác nhau, nên xung đột. (3) Có hai (`criss_cross.sh`):

```bash
source ./lib.sh
new_repo shop
save "base" a.txt 'a'
git branch feature
save "main 1" b.txt 'b'
git switch -q feature
save "feature 1" c.txt 'c'
git branch old-feature
tick; git merge -q main -m "main into feature"
git switch -q main
tick; git merge -q old-feature -m "feature into main"
echo "merge bases:"
git merge-base --all main feature | while read -r id; do git log -1 --format='  %s' "$id"; done | sort
```

```
merge bases:
  feature 1
  main 1
```

Khi đó `ort` merge các gốc với nhau thành một gốc ảo, rồi dùng nó làm gốc.

# Lỗi hay gặp

## 1. "Không xung đột nghĩa là đúng"

`misconception_silent.sh`: một nhánh đổi tên hàm, nhánh kia thêm file gọi tên cũ.

```bash
source ./lib.sh
new_repo shop
save "base" price.py 'def price():\n    return 10'
git switch -q -c feature
save "use price" shop.py 'from price import price\nprint(price() * 2)'
git switch -q main
save "rename" price.py 'def unit_price():\n    return 10'
run git merge -q feature -m "merge feature"
{ python3 -B shop.py 2>&1 || true; } | tail -1 | sed "s# (.*##"
```

```
$ git merge -q feature -m 'merge feature'
ImportError: cannot import name 'price' from 'price'
```

Vì sao: hai bên sửa hai file khác nhau, nên theo quy tắc thì không có xung đột. Git so chữ, không hiểu chương trình. Sửa: chạy test **sau** merge. Bài 027 bắt buộc nhánh phải cập nhật với `main` trước khi merge cũng vì lý do này.

## 2. Revert một merge rồi merge lại

`misconception_revert.sh`:

```
$ git merge feature
Already up to date.
$ ls
hours.txt
menu.txt
after reverting the revert:
$ ls
coffee.txt
hours.txt
menu.txt
```

Vì sao: `revert` thêm một commit xóa thay đổi, nhưng lịch sử vẫn ghi nhánh đã được merge. Merge base giờ là đầu của `feature`, nên không còn gì để ghép. Sửa: revert chính commit revert đó, rồi merge phần sửa mới.

## 3. Dùng `-X ours` để hết xung đột

`-X ours` chọn bản của mình ở **mọi** chỗ xung đột, và thay đổi của người kia biến mất không một lời báo. Khác nữa, `-s ours` bỏ toàn bộ nội dung nhánh kia. Chỉ dùng khi bạn đã đọc và chắc chắn muốn bỏ.

## 4. Để nhánh sống quá lâu

Merge base càng cũ thì càng nhiều chỗ cả hai bên đều đã đổi. Sửa: merge `main` vào nhánh thường xuyên, hoặc chia việc nhỏ hơn (bài 024).

# Tóm tắt

- Merge cần ba bản: gốc chung, bên mình, bên kia.
- Một bên đổi thì lấy bên đó; hai bên đổi khác nhau thì xung đột.
- Index giữ ba bản ở mức 1, 2, 3 cho tới khi `git add`.
- Git ghép chữ, không ghép ý nghĩa: luôn chạy test sau merge.
- Revert một merge không xóa việc "đã merge" khỏi lịch sử.

Bài tiếp theo: `034-packfiles-performance`, hàng nghìn ảnh chụp nằm gọn trong vài MB bằng cách nào.
