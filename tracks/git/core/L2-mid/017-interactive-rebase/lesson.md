---
title: "Rebase tương tác: dọn commit trước khi gửi đi"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L2-mid/016-rebase
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gộp, bỏ, sắp lại và đổi thông điệp của các commit chưa gửi đi.
2. Tách một commit lớn thành hai.
3. Dùng `--fixup` và `--autosquash` để sửa một commit cũ mà không phải sửa tay.
4. Đẩy nhánh đã viết lại bằng `--force-with-lease`, và giải thích vì sao không dùng `--force`.

# Giải thích

Lúc làm việc, lịch sử của bạn thường là: `Add cart`, `wip`, `fix typo`, `oops`. Người review và chính bạn sau sáu tháng cần thấy: `Add cart`, `Add coupon`. Bài 012 nói commit tốt trông thế nào; bài này biến lịch sử nháp thành lịch sử đó.

`git rebase -i <gốc>` mở một danh sách các commit phía trên `<gốc>`, **cũ nhất ở trên cùng**, ngược với `git log`. Bạn sửa danh sách như sửa văn bản; đóng lại thì Git làm theo.

| Chữ đầu dòng | Tác dụng |
|---|---|
| `pick` | giữ nguyên |
| `reword` | giữ thay đổi, sửa thông điệp |
| `squash` | gộp vào commit **phía trên**, ghép cả hai thông điệp |
| `fixup` | gộp vào commit phía trên, bỏ thông điệp này |
| `drop` | bỏ commit |
| đổi thứ tự dòng | đổi thứ tự commit |

Đây vẫn là rebase, nên quy tắc vàng của bài 016 còn nguyên: chỉ làm với commit **chưa ai khác dùng**.

# Ví dụ

Bình thường Git mở trình soạn thảo. Để chạy tự động, các script dưới đây sửa danh sách bằng code; bạn sẽ sửa bằng tay.

## Ví dụ mẫu (I Do)

### Bốn commit thành hai

`demo.sh`:

```
$ git log --oneline main..feature
e03089d fix typo in cart
2423ab0 Add coupon
eb4531b wip
ee7e6a2 Add cart
$ git rebase -q -i main
--- the list Git opens (oldest first):
pick ee7e6a2 # Add cart
pick eb4531b # wip
pick 2423ab0 # Add coupon
pick e03089d # fix typo in cart
--- after editing:
pick ee7e6a2 # Add cart
fixup eb4531b # wip
fixup e03089d # fix typo in cart
pick 2423ab0 # Add coupon
---
$ git log --oneline main..feature
b1781a4 Add coupon
eed1541 Add cart
$ cat cart.txt
giỏ hàng
xóa món
```

- Dòng `fix typo in cart` được **chuyển lên** dưới `wip`, để cả hai gộp vào `Add cart`.
- Hai commit còn lại kể đúng câu chuyện, và nội dung `cart.txt` là bản cuối cùng.

### Sửa một commit cũ, kiểu tự động

Bạn phát hiện lỗi chính tả thuộc về `Add cart`, nhưng sau nó đã có commit khác (`autosquash.sh`):

```
$ git add cart.txt
$ git commit -q --fixup ee7e6a2
$ git log --oneline main..feature
374bc22 fixup! Add cart
05f1ae0 Add coupon
ee7e6a2 Add cart
$ git rebase -q --autosquash main
$ git log --oneline main..feature
e7017a9 Add coupon
dd9d561 Add cart
```

`--fixup <id>` tạo commit có tên `fixup! Add cart`. `--autosquash` tự đặt nó vào đúng chỗ rồi gộp. Từ Git 2.44, `--autosquash` chạy được không cần `-i`.

### Tách một commit

`split.sh`:

```
$ git log --oneline --stat -1
406c57b Add cart and coupon
 cart.txt   | 1 +
 coupon.txt | 1 +
 2 files changed, 2 insertions(+)
$ git reset -q HEAD~1
$ git add cart.txt
$ git commit -q -m 'Add cart'
$ git add coupon.txt
$ git commit -q -m 'Add coupon'
$ git log --oneline
999477f Add coupon
9659349 Add cart
33e8eb6 Add menu
```

`git reset HEAD~1` gỡ commit nhưng để nguyên file; bài 019 giải thích kỹ. Muốn tách một commit ở **giữa** lịch sử, đánh dấu nó là `edit` trong danh sách, làm như trên, rồi `git rebase --continue`.

## Đẩy nhánh đã viết lại

`force_push.sh`: nhánh đã có trên server, bạn gộp hai commit rồi đẩy.

```
$ git reset -q --soft HEAD~2
$ git commit -q -m 'Add cart'
$ git push -q origin feature
To ../server.git
 ! [rejected]        feature -> feature (non-fast-forward)
error: failed to push some refs to '../server.git'
$ git push -q --force-with-lease origin feature
--- Minh pushes to the same branch
$ git push -q --force-with-lease origin feature
To ../server.git
 ! [rejected]        feature -> feature (stale info)
error: failed to push some refs to '../server.git'
```

1. `push` thường bị từ chối: server có commit mà lịch sử mới của bạn không có.
2. `--force-with-lease` đẩy đè, với điều kiện: server vẫn đúng như lần cuối bạn thấy.
3. Minh vừa đẩy thêm một commit. Lần này `--force-with-lease` **từ chối** (`stale info`). Nếu dùng `--force`, commit của Minh đã biến mất khỏi server.

## Cùng làm (We Do): gộp nhanh các commit cuối

Ba commit cuối cùng đều là một việc. Không cần `-i`:

```bash
git reset ____ HEAD~____
git status --short
git commit -m "____"
```

Gợi ý: cần gỡ ba commit nhưng giữ mọi thay đổi trong staging.

Đáp án (`we_do.sh`):

```
$ git reset -q --soft HEAD~3
$ git status --short
A  cart.txt
$ git commit -q -m 'Add cart'
$ git log --oneline
9af52a8 Add cart
33e8eb6 Add menu
```

## Tự làm (You Do)

Tạo một repo thử với vài commit nháp.

1. Bỏ hẳn commit `Add debug print` ở giữa, giữ commit sau nó. (`you_do.sh`)
2. Đổi thông điệp của commit thứ hai từ cuối bằng `reword`.
3. Đảo thứ tự hai commit cùng sửa một dòng. Điều gì xảy ra? Vì sao?

Bài 1:

```
$ git rebase -q -i HEAD~2
$ git log --oneline
b1fd9e1 Add cart
33e8eb6 Add menu
$ ls
cart.txt
menu.txt
```

Bài 3: xung đột. Commit thứ hai được viết dựa trên kết quả của commit thứ nhất; đảo lại thì nó không tìm thấy dòng cần sửa.

# Lỗi hay gặp

1. **Đọc danh sách từ trên xuống như `git log`.** Trong danh sách, dòng trên cùng là commit **cũ nhất**. `squash` gộp lên dòng phía trên nó, nên dòng đầu tiên không thể là `squash`.
2. **`git push --force` theo thói quen.** Nó xóa commit của người khác mà không hỏi. Luôn dùng `--force-with-lease`.
3. **Chạy `git fetch` ngay trước `--force-with-lease`.** Sau `fetch`, máy bạn "đã thấy" commit của Minh, nên điều kiện được thỏa và bản của Minh vẫn bị đè. Vừa `fetch` thì phải xem `git log origin/feature` trước khi đẩy.
4. **Dọn sau khi đã được review.** Người review mất dấu phần họ đã đọc. Dọn trước khi mở pull request, hoặc để nút "Squash and merge" làm lúc gộp.

# Tóm tắt

- `git rebase -i <gốc>` sửa danh sách commit, cũ nhất ở trên.
- `fixup` và `squash` gộp lên trên; `drop` bỏ; đổi dòng để sắp lại.
- `commit --fixup` rồi `rebase --autosquash` để sửa commit cũ.
- Đẩy lại bằng `--force-with-lease`, chỉ trên nhánh của mình.

Bài tiếp theo: `018-revert-and-cherry-pick`, sửa sai khi commit đã được gửi đi.
