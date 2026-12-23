title: Tag và release: đánh dấu bản đã phát hành
+ https://semver.org/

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

@@out demo.sh

Sau `git push origin main`, remote **chưa có** tag nào: lệnh `ls-remote` đầu tiên không in gì. Tag phải được đẩy riêng, từng cái, hoặc bằng `git push --follow-tags` để kèm các tag có chú thích.

### Có gì mới từ bản trước?

`describe.sh`:

@@out describe.sh

`v1.0.0-2-g...` nghĩa là: 2 commit sau `v1.0.0`, đang ở commit có id đó (chữ `g` là viết tắt của git). Danh sách `v1.0.0..HEAD` chính là nguyên liệu cho ghi chú phát hành.

### Sửa gấp bản cũ

`main` đang dở phiên bản 2, nhưng khách dùng 1.0.0 cần bản vá ngay (`hotfix.sh`):

@@out hotfix.sh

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

@@out we_do.sh

## Tự làm (You Do)

1. Chọn số tiếp theo sau `2.3.1` khi: (a) sửa lỗi chính tả trong thông báo; (b) đổi tên một tham số của hàm công khai; (c) thêm tham số tùy chọn.
2. In nội dung file `menu.txt` ở bản `v1.0.0` mà không chuyển nhánh. Xem cách `hotfix.sh` làm với `v1.0.1`.
3. Tạo tag trong một repo thử của bạn trên GitHub, đẩy lên, rồi tạo release từ nó.

Đáp án: (1) `2.3.2`, `3.0.0`, `2.4.0`. (2) `git show v1.0.0:menu.txt`.

# Lỗi hay gặp

`lightweight.sh`:

@@out lightweight.sh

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
=====QUIZ
# Quiz: Tag và release

Trả lời mà không mở lại bài.

1. Tag khác nhánh ở điểm nào?
2. Tag có chú thích lưu thêm những gì so với tag nhẹ?
3. Bản hiện tại là `3.1.7`. Số tiếp theo khi (a) thêm tính năng; (b) xóa một hàm công khai; (c) sửa lỗi?
4. Bạn tạo tag rồi `git push`, nhưng GitHub không có tag. Vì sao?
5. `v2.0.0-5-gab12cd3` nghĩa là gì?
6. Phát hiện `v1.2.0` đã phát hành thiếu một file. Dời tag sang commit mới có ổn không? Nên làm gì?
7. Viết lệnh liệt kê commit giữa `v1.1.0` và `v1.2.0`.
8. Vì sao nhánh sửa gấp nên mọc từ tag chứ không từ `main`?

<details><summary>Đáp án gợi ý</summary>

1. Nhánh di chuyển theo commit mới; tag đứng yên.
2. Người tạo, ngày, lời nhắn (và chữ ký nếu có).
3. (a) `3.2.0`; (b) `4.0.0`; (c) `3.1.8`.
4. Tag không được đẩy kèm. `git push origin <tag>` hoặc `--follow-tags`.
5. 5 commit sau `v2.0.0`, đang ở commit `ab12cd3`.
6. Không: người đã tải có bản khác. Phát hành `v1.2.1`.
7. `git log --oneline v1.1.0..v1.2.0`.
8. `main` có thay đổi chưa phát hành; bản vá chỉ được chứa bản sửa.

</details>
