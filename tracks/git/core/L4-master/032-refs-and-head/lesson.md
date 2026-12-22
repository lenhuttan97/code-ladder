---
title: ""Ref, HEAD và index: nhánh chỉ là một file 41 byte""
track: git/core
level: L4
prereqs:
  - tracks/git/core/L4-master/031-object-model
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Internals-Git-References
  - https://git-scm.com/docs/gitrevisions
  - https://git-scm.com/docs/git-reset
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chỉ ra file trong `.git` ứng với nhánh, tag và HEAD.
2. Dự đoán file nào đổi khi `commit`, `switch`, `reset`.
3. Giải thích detached HEAD và cứu commit làm trong trạng thái đó.
4. Mô tả ba bản của mỗi file: HEAD, index, thư mục làm việc.

# Giải thích

Bài 031 kết thúc với một kho đối tượng không bao giờ bị sửa. Vậy khi bạn commit hay đổi nhánh, cái gì thay đổi? Câu trả lời là vài con trỏ nhỏ.

## Ref là một cái tên trỏ tới một mã

- **Nhánh**: ref nằm trong `refs/heads/`, tự tiến lên khi bạn commit.
- **Tag**: ref nằm trong `refs/tags/`, đứng yên. Tag có chú thích trỏ tới một đối tượng tag riêng, đối tượng đó mới trỏ tới commit.
- **HEAD**: cho biết bạn đang ở đâu. Bình thường nó trỏ tới một **nhánh**, không trỏ thẳng tới commit.

## Index là bản nháp của commit kế tiếp

Mỗi file có thể có ba bản: trong commit HEAD, trong **index** (vùng staging), và trên đĩa. `git add` chép từ đĩa sang index. `git commit` biến index thành tree. `git status` so ba bản này với nhau.

# Ví dụ

## Ví dụ mẫu (I Do): đọc các file trong `.git`

`files.sh`:

```bash
source ./lib.sh
new_repo shop
save "add menu" menu.txt 'tea'
git branch feature
git tag v1
tick; git tag -a v2 -m "second release"

run cat .git/HEAD
run cat .git/refs/heads/main
run cat .git/refs/heads/feature
echo "tag v1 -> $(git cat-file -t "$(cat .git/refs/tags/v1)")"
echo "tag v2 -> $(git cat-file -t "$(cat .git/refs/tags/v2)")"
```

```
$ cat .git/HEAD
ref: refs/heads/main
$ cat .git/refs/heads/main
ac28e95f3246ee547b32b7c66da01fc414a9a953
$ cat .git/refs/heads/feature
ac28e95f3246ee547b32b7c66da01fc414a9a953
tag v1 -> commit
tag v2 -> tag
```

Nhánh là một file chứa 40 ký tự và một dấu xuống dòng: 41 byte. Vì vậy tạo nhánh gần như tức thì, dù repo lớn tới đâu. `v1` trỏ thẳng tới commit, còn `v2` (có `-a`) trỏ tới đối tượng tag.

Đọc thẳng file là để học. Trong script thật, dùng `git rev-parse`, vì ref có thể nằm trong file `packed-refs` hoặc trong định dạng reftable.

## Lệnh nào di chuyển con trỏ nào?

`moves.sh`:

```bash
source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
git switch -q -c feature
where() { echo "$1: HEAD=$(cat .git/HEAD) main=$(cut -c1-7 .git/refs/heads/main) feature=$(cut -c1-7 .git/refs/heads/feature)"; }
where "switch"
save "two" menu.txt 'coffee'
where "commit"
git reset -q --soft main
where "reset "
git switch -q --detach main
where "detach"
```

```
switch: HEAD=ref: refs/heads/feature main=18b30f1 feature=18b30f1
commit: HEAD=ref: refs/heads/feature main=18b30f1 feature=039bc12
reset : HEAD=ref: refs/heads/feature main=18b30f1 feature=18b30f1
detach: HEAD=18b30f1d0240cebc1cc4edb696875666b9c60196 main=18b30f1 feature=18b30f1
```

- `switch` chỉ đổi HEAD.
- `commit` tiến nhánh mà HEAD đang trỏ tới. HEAD vẫn ghi `refs/heads/feature`.
- `reset` kéo **nhánh** về chỗ khác, HEAD đi theo vì nó trỏ tới nhánh.
- `switch --detach` ghi thẳng mã commit vào HEAD. Đây là **detached HEAD**.

## Ba kiểu reset nhìn qua ba bản

`three_trees.sh` có hai commit (`tea`, rồi `coffee`), lùi một commit bằng ba cách:

```bash
source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
save "two" menu.txt 'coffee'
show() { echo "$1: HEAD=$(git show HEAD:menu.txt) index=$(git show :menu.txt) file=$(cat menu.txt)"; }
for mode in soft mixed hard; do
    git reset -q --hard ORIG_HEAD 2> /dev/null || true
    git reset -q "--$mode" HEAD~1
    show "$mode"
done
```

```
soft: HEAD=tea index=coffee file=coffee
mixed: HEAD=tea index=tea file=coffee
hard: HEAD=tea index=tea file=tea
```

Cả ba kiểu đều dời nhánh. `mixed` (mặc định) làm thêm việc đặt lại index. `hard` còn ghi đè file trên đĩa, nên là kiểu duy nhất có thể làm mất việc chưa commit.

## Cùng làm (We Do): đổi nhánh mà không đụng file

`we_do.sh` có hai commit `tea`, `coffee`, rồi dùng lệnh cấp thấp:

```bash
git update-ref refs/heads/backup "$(git rev-parse HEAD~1)"
git symbolic-ref HEAD refs/heads/backup
```

Dự đoán trước khi chạy:

```
git branch cho thấy đang ở nhánh:    ____
Nội dung menu.txt trong HEAD:        ____
Nội dung menu.txt trong index:       ____
git status báo:                      ____
```

Đáp án:

```
$ git branch
* backup
  main
$ git status --short
M  menu.txt
```

HEAD giờ là `tea`, còn index và file vẫn là `coffee`. Git thấy index khác HEAD nên báo thay đổi đã stage. `git switch` thật cập nhật luôn index và file; đó là phần việc nặng của nó.

## Tự làm (You Do)

1. Tạo ba nhánh rồi chạy `git pack-refs --all`. Các file nhánh đi đâu?
2. Commit thêm một lần. File nào xuất hiện lại, và Git tin bản nào?
3. Dùng `git rev-parse HEAD`, `HEAD~1`, `HEAD^{tree}`, `:menu.txt` trên repo của bạn. Mỗi cái là loại đối tượng gì?

Lời giải bài 1 và 2 (`you_do.sh`):

```
1. loose branch files: 0
3
2. after a commit: .git/refs/heads/main
```

Các ref dồn vào một file `packed-refs`. Khi nhánh tiến lên, Git ghi lại file riêng, và file riêng được ưu tiên.

# Lỗi hay gặp

## 1. Commit trong lúc detached HEAD rồi rời đi

`lost.sh`:

```bash
source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
git switch -q --detach
save "work on nothing" menu.txt 'coffee'
git switch -q main 2> /dev/null
run git log --oneline --all
run git reflog
git branch rescue 'HEAD@{1}'
run git log --oneline rescue
```

```
$ git log --oneline --all
18b30f1 one
$ git reflog
18b30f1 HEAD@{0}: checkout: moving from 7c69f7e48e2174fe33501705294c037753281de5 to main
7c69f7e HEAD@{1}: commit: work on nothing
18b30f1 HEAD@{2}: checkout: moving from main to HEAD
18b30f1 HEAD@{3}: commit (initial): one
$ git log --oneline rescue
7c69f7e work on nothing
18b30f1 one
```

Vì sao: commit được tạo, nhưng không nhánh nào trỏ tới, nên `log --all` không thấy. `reflog` ghi lại mọi vị trí HEAD từng đứng. Sửa: đặt nhánh lên commit đó. Muốn chủ động thì gõ `git switch -c <tên>` trước khi rời đi.

Reflog chỉ có trên máy bạn và có hạn. Mặc định, mục không còn tới được từ nhánh nào bị xóa sau 30 ngày.

## 2. "Nhánh chứa các commit"

Nhánh chỉ trỏ tới commit cuối; các commit trước tìm được nhờ lần theo cha. Vì vậy xóa nhánh đã merge không mất gì, và một commit có thể "thuộc" nhiều nhánh.

## 3. Tạo nhánh trong repo chưa có commit

`misconception_empty_branch.sh`:

```
$ cat .git/HEAD
ref: refs/heads/main
$ ls .git/refs/heads
$ git branch feature
fatal: not a valid object name: 'main'
```

Vì sao: HEAD trỏ tới `refs/heads/main`, nhưng file đó chưa tồn tại vì chưa có commit nào để trỏ. Sửa: commit lần đầu trước. Hoặc dùng `git switch -c feature`, lệnh này chỉ đổi nơi HEAD trỏ tới.

## 4. Sửa file trong `.git/refs` bằng tay

Ghi nhầm một ký tự là nhánh hỏng, và reflog không ghi lại gì. Sửa: dùng `git update-ref` hoặc `git branch -f`.

# Tóm tắt

- Nhánh và tag là tên trỏ tới mã; HEAD trỏ tới nhánh.
- Commit làm nhánh hiện tại tiến lên; `switch` đổi HEAD; `reset` dời nhánh.
- Detached HEAD nghĩa là HEAD giữ thẳng một mã commit.
- Ba bản của file: HEAD, index, đĩa. `soft`, `mixed`, `hard` dừng ở ba mức đó.
- Reflog cứu được commit không còn ai trỏ tới.

Bài tiếp theo: `033-merge-internals`, Git ghép hai nhánh bằng cách nào.
