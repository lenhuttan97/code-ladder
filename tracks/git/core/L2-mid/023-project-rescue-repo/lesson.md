---
title: "Mini-project: cứu một repo hỏng"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L2-mid/015-stash
  - tracks/git/core/L2-mid/016-rebase
  - tracks/git/core/L2-mid/017-interactive-rebase
  - tracks/git/core/L2-mid/018-revert-and-cherry-pick
  - tracks/git/core/L2-mid/019-reset-and-reflog
  - tracks/git/core/L2-mid/020-blame-and-bisect
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified
  - https://git-scm.com/docs/git-bisect
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khảo sát một repo lạ và liệt kê vấn đề **trước khi** sửa.
2. Chọn đúng lệnh cho từng vấn đề: nhầm nhánh, mất nhánh, lỗi ẩn, việc cất dở.
3. Sửa mà luôn có đường lùi.
4. Chứng minh repo đã ổn bằng kiểm tra tự động.

# Giải thích

Dự án này dùng lại bài 015 tới 020. Đồng nghiệp nhắn bạn rồi đi nghỉ:

> Cứu giúp mình repo cửa hàng. Mình lỡ làm phần điểm thưởng ngay trên `main`, đáng ra phải ở nhánh `loyalty`. Nhánh `coupon` có mã giảm giá mình lỡ xóa mất rồi. Khách báo tính tiền sai, bản `v1.0.0` thì vẫn đúng. À, hình như mình có cất thông tin liên hệ ở đâu đó. `main` đã có
> người khác dùng tới commit "Add address", hai commit điểm thưởng thì chưa push.

## Quy trình cứu hộ

1. **Nhìn trước, đừng gõ gì làm thay đổi.** `log`, `branch`, `status`, `stash list`, `reflog`.
2. **Tạo đường lùi.** `git branch backup` tốn không gì cả.
3. **Sửa từng việc một**, kiểm tra sau mỗi việc.
4. **Hỏi: commit này đã có ai dùng chưa?** Câu trả lời quyết định `reset` hay `revert`.

# Ví dụ

## Ví dụ mẫu (I Do): khảo sát

`look.sh`:

```
$ git log --oneline --decorate
dcf1a7f (HEAD -> main) Finish loyalty points
b7a53ef Start loyalty points
433d139 Add address
9e99228 Update menu
c60482a Clean up total
f3452f2 Add opening hours
62eb462 (tag: v1.0.0) Add menu
a6e6a64 Add total
$ git branch
* main
$ git status --short
$ git stash list
stash@{0}: On main: liên hệ
$ bash total.sh 100 3
103
```

Bốn vấn đề, và lệnh dự kiến:

| Thấy gì | Vấn đề | Lệnh |
|---|---|---|
| hai commit `loyalty points` trên `main` | nhầm nhánh, chưa push | `branch` rồi `reset` |
| chỉ có nhánh `main` | mất `coupon` | `reflog` rồi `branch` |
| `100 × 3` ra 103 | lỗi ẩn, đã có người dùng | `bisect` rồi `revert` |
| một mục trong stash | việc bị quên | `stash pop` rồi `commit` |

## Cùng làm (We Do): việc đầu tiên

Chuyển hai commit cuối sang nhánh `loyalty`:

```bash
git branch backup
git branch ____
git reset --hard HEAD~____
```

Gợi ý: vì sao phải tạo nhánh `loyalty` **trước** khi reset? Ở đây `reset` có vi phạm quy tắc "không viết lại lịch sử chung" không?

Đáp án: `loyalty`, `2`. Tạo nhánh trước để hai commit luôn có tên giữ chúng. Không vi phạm, vì hai commit này chưa push.

## Tự làm (You Do)

Tạo bản hỏng trong một thư mục mới của bạn:

```bash
bash practice.sh ~/rescue
cd ~/rescue
```

Sửa ba việc còn lại. Xong thì chạy `verify.sh` (nằm cạnh `practice.sh`) khi đang đứng trong repo. Kết quả cần đạt là sáu dòng `ok`:

```bash
# module: run inside a rescued repository: bash verify.sh
status=0
expect() {
    if eval "$2"; then echo "ok   $1"; else echo "MISS $1"; status=1; fi
}
expect "main has no loyalty points" '! git cat-file -e main:points.txt 2> /dev/null'
expect "branch loyalty has both commits" '[[ "$(git log --format=%s main..loyalty 2> /dev/null | grep -c "loyalty points")" == 2 ]]'
expect "branch coupon is back" 'git cat-file -e coupon:coupon.txt 2> /dev/null'
expect "total works on main" '[[ "$(git show main:total.sh | bash -s 100 3)" == 300 ]]'
expect "history was not rewritten" 'git merge-base --is-ancestor v1.0.0 main && git log --format=%s main | grep -q "^Clean up total$"'
expect "contact is committed" 'git cat-file -e main:contact.txt 2> /dev/null'
exit $status
```

Một vài gợi ý, chỉ đọc khi bí:

- Reflog có dòng ghi lúc commit `Add coupon`.
- Bisect cần một commit tốt. Tag nào đã được xác nhận là tốt?
- Commit gây lỗi nằm **trước** `Add address`, mà `Add address` đã có người dùng. Vậy `reset` hay `revert`?

### Lời giải

`solution.sh`, chạy từ đầu tới cuối:

```
== 0. keep a way back
$ git branch backup
== 1. two commits belong on their own branch
$ git branch loyalty
$ git reset -q --hard HEAD~2
$ git log --oneline -1
433d139 Add address
== 2. find the deleted branch
$ git reflog --format="%h %gs" | grep coupon
dcf1a7f checkout: moving from coupon to main
ad9da48 commit: Add coupon
433d139 checkout: moving from main to coupon
$ git branch coupon ad9da48
== 3. which commit broke the total?
c60482a93f0a207b45623e7b424f7120539f3c35 is the first bad commit
bisect found first bad commit
$ git revert --no-edit c60482a
[main 4324dc5] Revert "Clean up total"
 Date: Sun Mar 1 14:41:40 2026 +0700
 1 file changed, 1 insertion(+), 1 deletion(-)
$ bash total.sh 100 3
300
== 4. the forgotten stash
$ git stash pop -q
$ git commit -q -m 'Add contact'
== done
$ git log --oneline --graph --all --decorate --exclude=refs/heads/backup
* f420373 (HEAD -> main) Add contact
* 4324dc5 Revert "Clean up total"
| * ad9da48 (coupon) Add coupon
|/  
| * dcf1a7f (loyalty, backup) Finish loyalty points
| * b7a53ef Start loyalty points
|/  
* 433d139 Add address
* 9e99228 Update menu
* c60482a Clean up total
* f3452f2 Add opening hours
* 62eb462 (tag: v1.0.0) Add menu
* a6e6a64 Add total
== check
ok   main has no loyalty points
ok   branch loyalty has both commits
ok   branch coupon is back
ok   total works on main
ok   history was not rewritten
ok   contact is committed
```

Xong việc và đã kiểm tra thì xóa đường lùi: `git branch -D backup`.

# Lỗi hay gặp

1. **`git reset --hard v1.0.0` cho nhanh.** Phép tính đúng lại, nhưng mất luôn giờ mở cửa, bánh và địa chỉ, và làm hỏng máy của những người đã `pull`.
2. **Sửa tay `total.sh` rồi commit "fix".** Chạy được, nhưng không ai biết lỗi đến từ đâu, và commit gốc có thể còn làm hỏng chỗ khác. `bisect` rồi `git show` cho biết toàn bộ thay đổi của nó.
3. **`git stash pop` khi chưa xem.** Nếu nó thuộc về nhánh khác thì sẽ gây xung đột. Xem `git stash show -p` trước.
4. **Dọn dẹp quá sớm.** `git gc --prune=now` hay `git reflog expire` xóa đúng thứ bạn đang cần để cứu.

# Tóm tắt

- Nhìn, tạo đường lùi, sửa từng việc, kiểm tra.
- Chưa push thì `reset` được; đã có người dùng thì `revert`.
- Nhánh bị xóa còn trong `reflog`; lỗi ẩn tìm bằng `bisect`.
- Viết điều kiện "đã ổn" thành script để khỏi phải tin vào mắt.

Bài tiếp theo: `024-branching-strategies` (bậc L3), chọn cách chia nhánh cho cả nhóm.
