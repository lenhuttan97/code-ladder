---
title: "fetch và pull: đồng bộ với máy chủ"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L0-beginner/005-github-push-clone
  - tracks/git/core/L1-junior/009-merge
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-fetch
  - https://git-scm.com/docs/git-pull  # pull = fetch + merge hoặc rebase; pull.rebase, pull.ff
  - https://git-scm.com/docs/git-push  # non-fast-forward bị từ chối
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích `main` khác `origin/main` ở đâu.
- Dùng `fetch` để xem trước có gì mới, `pull` để lấy về và ghép.
- Xử lý khi `push` bị từ chối vì người khác đẩy trước.
- Lấy nhánh của đồng nghiệp về máy.

# Giải thích

Bài 005 dạy đẩy code lên khi chỉ có một mình. Có người thứ hai thì máy chủ đổi trong lúc bạn đang làm.

## 1. Ba bản của `main`

| Tên | Ở đâu | Khi nào đổi |
|---|---|---|
| `main` | máy bạn | khi bạn commit, gộp, pull |
| `origin/main` | máy bạn, là **bản ghi nhớ** về máy chủ | khi bạn fetch, pull, push |
| `main` trên máy chủ | GitHub | khi ai đó push |

`origin` là tên đặt cho địa chỉ máy chủ khi clone. `origin/main` không tự cập nhật: nó cho biết máy chủ thế nào ở **lần liên lạc gần nhất**.

## 2. `fetch` và `pull`

- `git fetch`: tải commit mới về, cập nhật `origin/main`. **Không** đụng tới file hay nhánh của bạn. Chạy lúc nào cũng an toàn.
- `git pull`: `fetch`, rồi ghép `origin/main` vào nhánh hiện tại.

## 3. Hai bên cùng có commit mới

Lúc này `pull` phải biết ghép kiểu nào. Git bản hiện nay dừng lại hỏi nếu bạn chưa chọn:

- `git pull --no-rebase`: tạo merge commit (bài 009).
- `git pull --rebase`: đặt commit của bạn lên **sau** commit của máy chủ, lịch sử thẳng một hàng.

Chọn một lần cho mọi repo: `git config --global pull.rebase true` (hoặc `false`). Theo thói quen của nhóm.

`--rebase` viết lại các commit **chưa push** của bạn thành commit mới. Với commit của riêng mình thì không sao; bài L2 về rebase nói rõ giới hạn.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`. `team.sh` dựng một "máy chủ" (repo trần `server.git`) và hai bản clone `lan/`, `minh/` trên cùng máy, nên bạn tập được mà không cần tài khoản GitHub. Dòng `# lan` nghĩa là chuyển sang máy của Lan.

## Ví dụ mẫu (I Do): xem trước rồi mới lấy

`demo.sh`: Minh thêm `hours.txt` và đẩy lên.

```text
# minh
$ git push -q
# lan
$ git status -sb
## main...origin/main
$ git fetch -q
$ git status -sb
## main...origin/main [behind 1]
$ ls
menu.txt
$ git log --format=%s main..origin/main
Add hours
$ git pull -q
$ ls
hours.txt
menu.txt
```

- `git status -sb` lần đầu không báo gì, dù máy chủ đã có commit mới. Nó so với `origin/main` cũ.
- Sau `fetch` mới thấy `[behind 1]`: kém một commit. File vẫn chưa đổi.
- `main..origin/main` liệt kê đúng những gì sắp lấy về. Đây là lúc xem đồng nghiệp đã làm gì.
- `pull` là fast-forward vì Lan chưa có commit riêng.

## Ví dụ mẫu, tiếp: push bị từ chối

`rejected.sh`: Minh đẩy trước, Lan đã commit rồi mới đẩy.

```text
# minh
# lan
$ git push
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs
$ git pull -q
fatal: Need to specify how to reconcile divergent branches.
$ git pull -q --rebase
$ git push -q
$ git log '--format=%an: %s'
lan: Add address
minh: Add hours
Lan: Add menu
```

- Git từ chối vì nhận push của Lan sẽ làm mất commit của Minh. Đây không phải lỗi, mà là bảo vệ.
- `git pull` dừng ở "divergent branches": hai bên đã rẽ, cần chọn cách ghép.
- Sau `--rebase`, commit của Lan nằm trên commit của Minh, và lần đẩy sau được nhận.

**Đừng** dùng `git push --force` để vượt qua: nó xóa commit của Minh khỏi máy chủ.

## Cùng làm (We Do): nhìn trước xung đột

Cả hai cùng sửa giá trà. Lan muốn biết Minh đã đổi gì trước khi ghép.

```bash
git ____ -q
git log --format='%an: %s' main..____
git diff main ____ -- menu.txt
```

Gợi ý: cần lệnh tải về mà không ghép.

Đáp án: `fetch`, `origin/main`, `origin/main`. Kết quả (`we_do.sh`):

```text
# minh
# lan
$ git fetch -q
$ git log '--format=%an: %s' main..origin/main
minh: Lower price
$ git diff main origin/main -- menu.txt
diff --git a/menu.txt b/menu.txt
index 7567558..12404f0 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1 +1 @@
-trà 35000
+trà 25000
```

Cùng một dòng, vậy `pull` sẽ có xung đột. Biết trước thì có thể hỏi Minh, rồi xử lý như bài 010.

## Tự làm (You Do)

1. Minh đẩy nhánh `add-milk`. Lan lấy nhánh đó về và xem file. So với `you_do.sh`:

```text
# minh
$ git push -q -u origin add-milk
# lan
$ git branch -r
  origin/main
$ git fetch -q
$ git branch -r
  origin/HEAD -> origin/main
  origin/add-milk
  origin/main
$ git switch add-milk
Switched to a new branch 'add-milk'
branch 'add-milk' set up to track 'origin/add-milk'.
$ ls
menu.txt
milk.txt
```

Trước `fetch`, Lan không thấy nhánh mới. `git switch add-milk` tự tạo nhánh ở máy và gắn với `origin/add-milk`.

2. Chạy lại `rejected.sh` nhưng thay `--rebase` bằng `--no-rebase`. Xem `git log --graph`, khác gì?
3. Trong một dự án thật, chạy `git fetch` rồi `git status`. Bạn đang kém hay hơn mấy commit?

# Lỗi hay gặp

## 1. Tin `git status` mà chưa fetch

"Up to date with origin/main" chỉ đúng so với lần liên lạc gần nhất. Cách sửa: `git fetch` trước.

## 2. Dùng `--force` khi bị từ chối

Đẩy được, nhưng commit của người khác biến mất khỏi máy chủ. Cách sửa: `git pull --rebase` rồi `git push`. Lỡ làm rồi: người có commit bị mất chỉ cần đẩy lại từ máy của họ, nên báo ngay.

## 3. `pull` khi đang sửa dở

Git từ chối nếu file bạn sửa sẽ bị ghi đè, và `--rebase` từ chối khi còn thay đổi chưa commit. Cách sửa: commit hoặc stash trước.

# Tóm tắt

- `origin/main` là trí nhớ về máy chủ, chỉ mới khi bạn liên lạc.
- `fetch` tải về để xem; `pull` = `fetch` + ghép.
- Push bị từ chối: lấy về, ghép, đẩy lại. Không `--force`.
- Chọn sẵn `pull.rebase` để khỏi bị hỏi.

Bài tiếp theo: `012-commit-messages` — viết commit để người khác hiểu.
