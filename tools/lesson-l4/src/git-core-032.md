title: "Ref, HEAD và index: nhánh chỉ là một file 41 byte"
+ https://git-scm.com/docs/gitrevisions
+ https://git-scm.com/docs/git-reset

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

@@code files.sh

@@out files.sh

Nhánh là một file chứa 40 ký tự và một dấu xuống dòng: 41 byte. Vì vậy tạo nhánh gần như tức thì, dù repo lớn tới đâu. `v1` trỏ thẳng tới commit, còn `v2` (có `-a`) trỏ tới đối tượng tag.

Đọc thẳng file là để học. Trong script thật, dùng `git rev-parse`, vì ref có thể nằm trong file `packed-refs` hoặc trong định dạng reftable.

## Lệnh nào di chuyển con trỏ nào?

@@code moves.sh

@@out moves.sh

- `switch` chỉ đổi HEAD.
- `commit` tiến nhánh mà HEAD đang trỏ tới. HEAD vẫn ghi `refs/heads/feature`.
- `reset` kéo **nhánh** về chỗ khác, HEAD đi theo vì nó trỏ tới nhánh.
- `switch --detach` ghi thẳng mã commit vào HEAD. Đây là **detached HEAD**.

## Ba kiểu reset nhìn qua ba bản

`three_trees.sh` có hai commit (`tea`, rồi `coffee`), lùi một commit bằng ba cách:

@@code three_trees.sh

@@out three_trees.sh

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

@@out we_do.sh

HEAD giờ là `tea`, còn index và file vẫn là `coffee`. Git thấy index khác HEAD nên báo thay đổi đã stage. `git switch` thật cập nhật luôn index và file; đó là phần việc nặng của nó.

## Tự làm (You Do)

1. Tạo ba nhánh rồi chạy `git pack-refs --all`. Các file nhánh đi đâu?
2. Commit thêm một lần. File nào xuất hiện lại, và Git tin bản nào?
3. Dùng `git rev-parse HEAD`, `HEAD~1`, `HEAD^{tree}`, `:menu.txt` trên repo của bạn. Mỗi cái là loại đối tượng gì?

Lời giải bài 1 và 2 (`you_do.sh`):

@@out you_do.sh

Các ref dồn vào một file `packed-refs`. Khi nhánh tiến lên, Git ghi lại file riêng, và file riêng được ưu tiên.

# Lỗi hay gặp

## 1. Commit trong lúc detached HEAD rồi rời đi

`lost.sh`:

@@code lost.sh

@@out lost.sh

Vì sao: commit được tạo, nhưng không nhánh nào trỏ tới, nên `log --all` không thấy. `reflog` ghi lại mọi vị trí HEAD từng đứng. Sửa: đặt nhánh lên commit đó. Muốn chủ động thì gõ `git switch -c <tên>` trước khi rời đi.

Reflog chỉ có trên máy bạn và có hạn. Mặc định, mục không còn tới được từ nhánh nào bị xóa sau 30 ngày.

## 2. "Nhánh chứa các commit"

Nhánh chỉ trỏ tới commit cuối; các commit trước tìm được nhờ lần theo cha. Vì vậy xóa nhánh đã merge không mất gì, và một commit có thể "thuộc" nhiều nhánh.

## 3. Tạo nhánh trong repo chưa có commit

`misconception_empty_branch.sh`:

@@out misconception_empty_branch.sh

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
=====QUIZ
# Quiz: Ref, HEAD và index

Trả lời mà không mở lại bài.

1. Trong một repo bình thường, file `.git/HEAD` chứa gì? Khi detached thì chứa gì?
2. Vì sao tạo nhánh trong repo 10 GB vẫn tức thì?
3. Đang ở nhánh `feature`, bạn commit. Những file nào trong `.git` đổi nội dung: `HEAD`, `refs/heads/feature`, `refs/heads/main`?
4. Điền nội dung ba bản sau `git reset HEAD~1` (mixed), biết commit trước là `A`, commit cuối là `B`, không có thay đổi khác.
5. Kiểu `reset` nào có thể làm mất việc chưa commit?
6. Đồng nghiệp nói: "Xóa nhánh đã merge sẽ mất các commit của nó." Sai ở đâu?
7. Bạn commit khi detached rồi `git switch main`. Viết hai lệnh để cứu commit đó.
8. Tag thường và tag có chú thích khác nhau thế nào trong kho đối tượng?

<details><summary>Đáp án gợi ý</summary>

1. `ref: refs/heads/<nhánh>`. Khi detached: thẳng mã của một commit.
2. Nhánh chỉ là một ref dài 41 byte. Không file nào được chép.
3. Chỉ `refs/heads/feature`. Sai thường gặp: nghĩ `HEAD` đổi; nó vẫn ghi tên nhánh.
4. HEAD = A, index = A, đĩa = B.
5. `--hard`, vì nó ghi đè file trên đĩa.
6. Nhánh chỉ trỏ tới commit cuối. Commit đã merge vẫn tới được từ nhánh kia.
7. `git reflog` để tìm mã, rồi `git branch rescue <mã>`.
8. Tag thường trỏ thẳng tới commit. Tag có chú thích là một đối tượng riêng chứa người tạo, ngày, thông điệp và trỏ tới commit.

</details>
