---
title: "Gộp nhánh: fast-forward và merge commit"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L1-junior/008-branches
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-merge  # fast-forward, --no-ff, ORIG_HEAD
  - https://git-scm.com/docs/git-reset
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Gộp một nhánh vào nhánh đang đứng.
- Nhìn đồ thị commit và đoán trước Git sẽ fast-forward hay tạo merge commit.
- Đọc `git log --graph`.
- Hoàn tác một lần gộp chưa push.

# Giải thích

Bài 008 để tính năng nằm yên trên nhánh riêng. **Gộp** (merge) đưa các commit của nhánh đó vào nhánh khác. Quy tắc cần nhớ: đứng ở nơi **nhận**, gọi tên nhánh **cho**.

```bash
git switch main
git merge add-hours
```

Chuyện xảy ra tiếp theo tùy vào `main` có đi thêm bước nào từ lúc tách nhánh hay không.

## 1. Fast-forward: chỉ dời nhãn

```
A --- B              main đứng yên ở A
^     ^
main  add-hours
```

`main` chưa có commit mới, nên Git chỉ việc **dời nhãn** `main` tới B. Không sinh commit nào. Lịch sử thẳng một hàng.

## 2. Merge commit: hai đường đã rẽ

```
A --- C          main
 \
  B              add-hours
```

Cả hai bên đều có commit mới. Không dời nhãn được, vì như vậy sẽ bỏ mất C. Git so ba bản: **tổ tiên chung** A, bản của `main`, bản của nhánh; lấy thay đổi của cả hai bên; rồi tạo một commit mới có **hai cha**. Đó là **merge commit**.

Hai bên sửa cùng một chỗ thì Git dừng lại hỏi bạn: đó là xung đột, bài 010.

## 3. Tự chọn

- `git merge --no-ff nhánh`: luôn tạo merge commit, kể cả khi dời nhãn được. Lịch sử cho thấy một nhóm commit thuộc cùng một tính năng.
- `git merge --ff-only nhánh`: chỉ chấp nhận dời nhãn, không được thì dừng.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): fast-forward

`fast_forward.sh`:

```text
$ git log --all --graph '--format=%s (%D)'
* Add hours (add-hours)
* Add menu (HEAD -> main)
$ git merge add-hours --stat
Updating bcb9da3..ccabf99
Fast-forward
 hours.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 hours.txt
$ git log --graph '--format=%s (%D)'
* Add hours (HEAD -> main, add-hours)
* Add menu ()
```

- Trước khi gộp, `add-hours` nằm ngay trên `main` thành một đường thẳng: chắc chắn dời nhãn được.
- Dòng `Fast-forward` xác nhận. Đồ thị sau đó vẫn hai commit, chỉ có nhãn `main` lên đỉnh.

## Ví dụ mẫu, tiếp: merge commit

`merge_commit.sh`: giống trên, nhưng `main` có thêm commit `Add address` sau khi tách nhánh.

```text
$ git merge add-hours --no-edit
Merge made by the 'ort' strategy.
 hours.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 hours.txt
$ git log --graph '--format=%s (%D)'
*   Merge branch 'add-hours' (HEAD -> main)
|\  
| * Add hours (add-hours)
* | Add address ()
|/  
* Add menu ()
$ ls
address.txt
hours.txt
menu.txt
Số commit cha: 2
```

- Đọc đồ thị từ dưới lên: từ `Add menu` rẽ hai đường, rồi nhập lại ở `Merge branch`.
- `ls` có đủ file của cả hai bên. Đây là điều gộp nhánh hứa hẹn.
- `--no-edit` dùng luôn thông điệp mặc định; bỏ nó thì Git mở trình soạn thảo.

## Cùng làm (We Do): giữ dấu vết của tính năng

Nhánh `add-hours` có hai commit nhỏ, `main` chưa đi thêm bước nào. Muốn lịch sử của `main` hiện một mục duy nhất cho tính năng này.

```bash
git switch main
git merge ____ add-hours
git log --graph --format=%s
git log ____ --format=%s
```

Gợi ý: mặc định Git sẽ dời nhãn. Lệnh cuối chỉ đi theo cha thứ nhất.

Đáp án: `--no-ff`, `--first-parent`. Kết quả (`no_ff.sh`):

```text
$ git merge --no-ff -q --no-edit add-hours
$ git log --graph --format=%s
*   Merge branch 'add-hours'
|\  
| * Fix hours
| * Add hours
|/  
* Add menu
$ git log --first-parent --format=%s
Merge branch 'add-hours'
Add menu
```

`--first-parent` cho một bản tóm tắt: mỗi tính năng một dòng. Nút "Merge pull request" trên GitHub mặc định cũng tạo merge commit kiểu này.

## Tự làm (You Do)

1. Từ một commit `First post`, tạo hai nhánh `second` và `third`, mỗi nhánh thêm một file. Gộp lần lượt cả hai vào `main`. **Đoán trước**: lần gộp nào là fast-forward? So với `you_do.sh`:

```text
$ git merge -q second
$ git merge -q --no-edit third
$ git log --graph --format=%s
*   Merge branch 'third'
|\  
| * Third post
* | Second post
|/  
* First post
$ ls
one.txt
three.txt
two.txt
```

2. Gộp lại một nhánh đã gộp rồi. Git trả lời gì?
3. Thử `git merge --ff-only` khi hai bên đã rẽ. Có gì thay đổi trong repo không?

# Lỗi hay gặp

## 1. Gộp ngược chiều

Đang đứng ở `add-hours` mà gõ `git merge main` thì `main` không nhận được gì; nhánh của bạn mới là bên nhận. Cách sửa: `git branch --show-current` trước khi gộp. (Gộp ngược như vậy đôi khi là cố ý, để cập nhật nhánh: bài 013.)

## 2. Muốn bỏ lần gộp vừa rồi

`undo.sh`: vừa gộp nhầm `experiment` vào `main`, **chưa push**.

```text
$ git log --format=%s -1
Merge branch 'experiment'
$ git reset --hard -q ORIG_HEAD
$ git log --format=%s
Add address
Add menu
$ git branch --no-merged
  experiment
```

`ORIG_HEAD` là chỗ nhánh đứng ngay trước lần gộp. `reset --hard` đưa nhãn về đó, và **xóa mọi thay đổi chưa commit**, nên hãy chắc `git status` đang sạch. Nhánh `experiment` vẫn nguyên. Đã push thì không dùng cách này; dùng `git revert` (L2).

## 3. Gộp khi đang có thay đổi dở

Git có thể từ chối, hoặc tệ hơn, trộn việc dở của bạn vào lúc giải quyết xung đột. Cách sửa: commit hoặc stash trước, `git status` sạch rồi mới gộp.

# Tóm tắt

- Đứng ở nhánh nhận, `git merge <nhánh cho>`.
- Nhánh nhận chưa đi thêm: fast-forward, chỉ dời nhãn. Đã rẽ: merge commit có hai cha.
- `--no-ff` giữ dấu vết tính năng; `git log --graph` để nhìn hình dạng.
- Gộp nhầm, chưa push: `git reset --hard ORIG_HEAD`.

Bài tiếp theo: `010-merge-conflicts` — khi hai bên sửa cùng một chỗ.
