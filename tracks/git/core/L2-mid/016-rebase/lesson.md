---
title: "Rebase: đặt lại commit của mình lên bản mới nhất"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L1-junior/010-merge-conflicts
  - tracks/git/core/L1-junior/011-fetch-and-pull
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Branching-Rebasing
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ lịch sử trước và sau khi `merge`, và trước và sau khi `rebase`.
2. Rebase nhánh của mình lên `main`, xử lý xung đột, hoặc hủy giữa chừng.
3. Giải thích vì sao id của commit thay đổi sau rebase.
4. Áp dụng quy tắc: không rebase nhánh mà người khác đang dùng.

# Giải thích

Bài 009 gộp nhánh bằng merge. Khi nhánh của bạn sống vài ngày, `main` đã đi tiếp. Bạn cần đưa thay đổi mới của `main` vào nhánh mình. Có hai cách.

- **Merge** tạo thêm một commit nối hai dòng lịch sử. Không sửa gì của quá khứ.
- **Rebase** lấy từng commit của bạn và **làm lại** nó trên đầu `main`, như thể bạn vừa mới bắt đầu nhánh hôm nay.

## Vì sao id thay đổi

Id của commit tính từ nội dung, thông điệp, thời gian và **commit cha**. Rebase đổi cha, nên mỗi commit được làm lại là một commit **mới** với id mới. Bản cũ không bị sửa; nó chỉ không còn nhánh nào trỏ tới.

## Quy tắc vàng

Người khác đang giữ các commit cũ. Nếu bạn thay chúng bằng bản mới rồi đẩy lên, máy họ có cả hai bộ. Vì vậy: **chỉ rebase những commit chưa ai khác dùng**. Nhánh riêng của bạn thì được. `main` và nhánh làm chung thì không.

# Ví dụ

Tình huống chung: nhánh `feature` có hai commit, và `main` có thêm một commit trong lúc đó.

## Ví dụ mẫu (I Do)

### Cách merge

`merge_way.sh`:

```
$ git merge -q -m 'Merge main into feature' main
$ git log --oneline --graph
*   a995aaa Merge main into feature
|\  
| * e0b2263 Fix typo
* | 8f7dc18 Add checkout
* | ee7e6a2 Add cart
|/  
* 33e8eb6 Add menu
```

Lịch sử đúng sự thật nhưng có thêm một commit nối. Mười lần cập nhật là mười commit như vậy.

### Cách rebase

`demo.sh`:

```
$ git log --oneline --graph --all
* e0b2263 Fix typo
| * 8f7dc18 Add checkout
| * ee7e6a2 Add cart
|/  
* 33e8eb6 Add menu
$ git rebase -q main
$ git log --oneline --graph --all
* c65dcae Add checkout
* 472549c Add cart
* e0b2263 Fix typo
* 33e8eb6 Add menu
$ git switch -q main
$ git merge --ff-only feature
Updating e0b2263..c65dcae
Fast-forward
 cart.txt     | 1 +
 checkout.txt | 1 +
 2 files changed, 2 insertions(+)
 create mode 100644 cart.txt
 create mode 100644 checkout.txt
$ git log --oneline -1
c65dcae Add checkout
```

So hai hình:

- Trước: hai nhánh tách ra từ `Add menu`.
- Sau: `Add cart` và `Add checkout` đứng **trên** `Fix typo`, và id của cả hai đã đổi.
- Lịch sử là đường thẳng, nên gộp vào `main` chỉ là fast-forward.

### Xung đột khi rebase

`conflict.sh`: `main` đổi tên món, còn bạn đổi giá trên cùng dòng.

```
$ git rebase main
Rebasing (1/1)
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
error: could not apply 7b37a0f... Raise price
Could not apply 7b37a0f... # Raise price
$ cat menu.txt
<<<<<<< HEAD
trà sen 30000
=======
trà 35000
>>>>>>> 7b37a0f (Raise price)
$ git add menu.txt
$ git rebase --continue
[detached HEAD ade80ff] Raise price
 1 file changed, 1 insertion(+), 1 deletion(-)
Successfully rebased and updated refs/heads/feature.
$ git log --oneline
ade80ff Raise price
c2f3746 Rename drink
bcb9da3 Add menu
```

- Git làm lại từng commit, và dừng ở commit gặp xung đột.
- Sửa file, `git add`, rồi `git rebase --continue`. **Không** `git commit`.
- Phần `HEAD` ở đây là bản của `main`, phần dưới là commit của bạn. Ngược với cảm giác khi merge, vì lúc này bạn đang đứng trên `main` và đặt lại từng commit của mình.

## Cùng làm (We Do): push bị từ chối

Lan và Minh cùng làm trên `main`. Minh push trước. Lan có một commit chưa push và bị từ chối. Điền lệnh để lịch sử vẫn thẳng:

```bash
git push                # rejected
git pull ____
git push
```

Gợi ý: commit của Lan chưa ai khác có. Quy tắc vàng cho phép làm gì với nó?

Đáp án (`we_do.sh`):

```
$ git push
To ../server.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '../server.git'
$ git pull -q --rebase
$ git push -q
$ git log --oneline --graph
* 4cac754 Lan adds cart
* f348600 Minh fixes typo
* 33e8eb6 Add menu
```

Muốn mọi lần `pull` đều như vậy: `git config --global pull.rebase true`.

## Tự làm (You Do)

1. Bắt đầu một rebase có xung đột rồi đổi ý. Lệnh nào đưa mọi thứ về như trước?
2. Vẽ lịch sử của `main` và `feature` trong `demo.sh` ra giấy, trước và sau rebase, có ghi id.
3. Nhánh của bạn đã push và **chỉ mình bạn** dùng. Rebase xong thì `git push` có được không? Bài 017 trả lời.

Bài 1 (`you_do.sh`):

```
$ git status --short --branch
## HEAD (no branch)
UU menu.txt
$ git rebase --abort
back to the same commit: yes
```

Dòng `## HEAD (no branch)` cho biết đang ở giữa một rebase.

## Chọn cách nào?

| Tình huống | Nên dùng |
|---|---|
| cập nhật nhánh riêng theo `main` | rebase |
| gộp nhánh đã xong vào `main` | merge, hoặc nút gộp trên pull request |
| nhánh nhiều người cùng làm | merge |

Nhóm đã có quy ước thì theo quy ước của nhóm.

# Lỗi hay gặp

## 1. Rebase nhánh mà người khác đang dùng

`shared_branch.sh`: Lan rebase nhánh chung rồi đẩy đè. Minh, đang có bản cũ, kéo về:

```
Minh pulls after Lan rewrote the branch:
$ git log --format=%s
Merge branch 'feature' into feature
Add cart
Fix typo
Minh adds coupon
Add cart
Add menu
```

`Add cart` xuất hiện **hai lần**: bản cũ trong máy Minh và bản làm lại của Lan. Với hai mươi commit thì lịch sử thành một mớ rối, và xung đột cũ quay lại.

## 2. Chạy `git commit` khi đang rebase

Bạn tạo thêm một commit ngoài ý muốn, rồi `--continue` lại có thêm commit nữa. Sau khi sửa xung đột chỉ cần `git add` và `git rebase --continue`.

## 3. Hoảng khi thấy id đổi

Đó là hành vi đúng. Nội dung vẫn vậy, và bản cũ còn tìm lại được bằng `git reflog` (bài 019).

# Tóm tắt

- Merge nối hai dòng lịch sử; rebase làm lại commit của bạn trên đầu nhánh kia.
- Commit được làm lại có id mới.
- Xung đột: sửa, `add`, `rebase --continue`; đổi ý thì `rebase --abort`.
- Không rebase commit mà người khác đang dùng.

Bài tiếp theo: `017-interactive-rebase`, dọn các commit của mình trước khi gửi đi.
