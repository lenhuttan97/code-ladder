---
title: "Tag và release: đánh dấu bản đã phát hành"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L1-junior/013-pull-requests
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-tag
  - https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
  - https://semver.org/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gắn tag có chú thích cho một commit và đẩy nó lên remote.
2. Chọn số phiên bản tiếp theo theo Semantic Versioning.
3. Liệt kê những gì đã đổi kể từ bản trước.
4. Sửa gấp một bản cũ, và tạo release trên GitHub từ tag.

# Giải thích

Khách báo lỗi ở "bản tuần trước". Đó là commit nào? Nhánh thì luôn di chuyển. Ta cần một cái tên **đứng yên**.

**Tag** là tên gắn vào một commit và không đổi nữa. Có hai loại:

- **Có chú thích** (`git tag -a`): lưu người tạo, ngày, lời nhắn. Dùng cho phiên bản.
- **Nhẹ** (`git tag ten`): chỉ là một cái tên. Dùng để đánh dấu tạm cho riêng mình.

**Release** là khái niệm của GitHub, không phải của Git: một trang gắn với tag, có ghi chú thay đổi và file để tải.

## Đặt số phiên bản

Semantic Versioning dùng ba số `CHÍNH.PHỤ.VÁ`:

| Thay đổi | Tăng | Ví dụ |
|---|---|---|
| người đang dùng phải sửa code của họ | chính | `1.4.2` thành `2.0.0` |
| thêm tính năng, cái cũ vẫn chạy | phụ | `1.4.2` thành `1.5.0` |
| chỉ sửa lỗi | vá | `1.4.2` thành `1.4.3` |

Tăng một số thì các số bên phải về 0. Nếu nhóm viết commit theo Conventional Commits (bài 012) thì suy ra được luôn: `feat` tăng phụ, `fix` tăng vá, dấu `!` tăng chính.

# Ví dụ

## Ví dụ mẫu (I Do)

### Gắn và đẩy tag

`demo.sh`:

```
$ git tag -a v1.0.0 -m 'Bản đầu tiên'
$ git tag -a v1.0.1 -m 'Sửa giá'
$ git tag --list 'v1.*' -n1
v1.0.0          Bản đầu tiên
v1.0.1          Sửa giá
$ git push -q origin main
$ git ls-remote --tags origin
$ git push -q origin v1.0.0 v1.0.1
$ git ls-remote --tags origin | grep -v "\^{}"
refs/tags/v1.0.0
refs/tags/v1.0.1
```

Sau `git push origin main`, remote **chưa có** tag nào: lệnh `ls-remote` đầu tiên không in gì. Tag phải được đẩy riêng, từng cái, hoặc bằng `git push --follow-tags` để kèm các tag có chú thích.

### Có gì mới từ bản trước?

`describe.sh`:

```
$ git describe
v1.0.0-2-g117555c
$ git log --oneline v1.0.0..HEAD
117555c fix: wrong price
d18b963 feat: add cart
$ git show --no-patch --format=%s v1.0.0
tag v1.0.0
Tagger: Lan <lan@example.com>

Bản đầu tiên
Add menu
```

`v1.0.0-2-g...` nghĩa là: 2 commit sau `v1.0.0`, đang ở commit có id đó (chữ `g` là viết tắt của git). Danh sách `v1.0.0..HEAD` chính là nguyên liệu cho ghi chú phát hành.

### Sửa gấp bản cũ

`main` đang dở phiên bản 2, nhưng khách dùng 1.0.0 cần bản vá ngay (`hotfix.sh`):

```
$ git switch -q -c hotfix-1.0 v1.0.0
$ git tag -a v1.0.1 -m 'Sửa giá'
$ git log --oneline --graph --all
* 9dfe7c8 Fix price
| * bfbdc3c Start version 2
|/  
* 020d47e Add menu
$ git show v1.0.1:menu.txt
trà 30000
```

Nhánh mọc từ **tag**, nên `v1.0.1` không dính gì của phiên bản 2. Xong thì nhớ đưa bản sửa vào `main` bằng cherry-pick (bài 018).

## Release trên GitHub

1. Mở repo, chọn **Releases**, **Draft a new release**.
2. Chọn tag đã đẩy.
3. Bấm **Generate release notes** để có danh sách pull request, rồi viết lại cho **người dùng** hiểu.
4. Bản thử nghiệm thì đánh dấu **Set as a pre-release**.

Bằng dòng lệnh, nếu đã cài GitHub CLI: `gh release create v1.0.1 --generate-notes`.

## Cùng làm (We Do): số tiếp theo là gì?

Bản hiện tại `v1.4.2`. Hai commit từ đó tới giờ: `feat: add coupon` và `fix: typo`.

```bash
git log --format=%s ____..HEAD
git tag -a ____ -m "Thêm mã giảm giá"
```

Gợi ý: có cả tính năng lẫn sửa lỗi thì theo thay đổi nào?

Đáp án (`we_do.sh`): theo thay đổi **lớn nhất**, nên là `v1.5.0`.

```
$ git log --format=%s v1.4.2..HEAD
fix: typo
feat: add coupon
$ git tag -a v1.5.0 -m 'Thêm mã giảm giá'
$ git describe
v1.5.0
```

## Tự làm (You Do)

1. Chọn số tiếp theo sau `2.3.1` khi: (a) sửa lỗi chính tả trong thông báo; (b) đổi tên một tham số của hàm công khai; (c) thêm tham số tùy chọn.
2. In nội dung file `menu.txt` ở bản `v1.0.0` mà không chuyển nhánh. Xem cách `hotfix.sh` làm với `v1.0.1`.
3. Tạo tag trong một repo thử của bạn trên GitHub, đẩy lên, rồi tạo release từ nó.

Đáp án: (1) `2.3.2`, `3.0.0`, `2.4.0`. (2) `git show v1.0.0:menu.txt`.

# Lỗi hay gặp

`lightweight.sh`:

```
$ git tag nhap
$ git tag -a v1.0.0 -m 'Bản đầu tiên'
$ git cat-file -t nhap
commit
$ git cat-file -t v1.0.0
tag
$ git tag v1.0.0
fatal: tag 'v1.0.0' already exists
$ git switch v1.0.0
fatal: a branch is expected, got tag 'v1.0.0'
```

1. **Dùng tag nhẹ cho phiên bản.** `nhap` chỉ trỏ thẳng tới commit, không có người tạo hay ngày. Phiên bản thì dùng `-a`.
2. **Tạo lại tag đã có.** Git từ chối. Đừng ép bằng `-f` với tag đã đẩy: người đã tải `v1.0.0` sẽ có nội dung khác với người tải sau. Sai thì phát hành `v1.0.1`.
3. **Commit khi đang đứng ở tag.** `git switch v1.0.0` bị từ chối vì tag không phải nhánh. Thêm `--detach` thì vào xem được, nhưng không có nhánh nào giữ commit mới. Muốn sửa thì tạo nhánh như `hotfix.sh`.
4. **Quên đẩy tag.** Trên máy có mà GitHub không thấy.

# Tóm tắt

- Tag là tên đứng yên cho một commit; phiên bản dùng tag có chú thích.
- Tag phải đẩy riêng.
- `CHÍNH.PHỤ.VÁ`: phá vỡ, thêm mới, sửa lỗi.
- `git log <tag>..HEAD` cho biết có gì mới.
- Không di chuyển tag đã phát hành; ra bản vá mới.

Bài tiếp theo: `022-github-actions-intro`, để máy tự chạy test cho mỗi pull request.
