title: Rebase tương tác: dọn commit trước khi gửi đi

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

@@out demo.sh

- Dòng `fix typo in cart` được **chuyển lên** dưới `wip`, để cả hai gộp vào `Add cart`.
- Hai commit còn lại kể đúng câu chuyện, và nội dung `cart.txt` là bản cuối cùng.

### Sửa một commit cũ, kiểu tự động

Bạn phát hiện lỗi chính tả thuộc về `Add cart`, nhưng sau nó đã có commit khác (`autosquash.sh`):

@@out autosquash.sh

`--fixup <id>` tạo commit có tên `fixup! Add cart`. `--autosquash` tự đặt nó vào đúng chỗ rồi gộp. Từ Git 2.44, `--autosquash` chạy được không cần `-i`.

### Tách một commit

`split.sh`:

@@out split.sh

`git reset HEAD~1` gỡ commit nhưng để nguyên file; bài 019 giải thích kỹ. Muốn tách một commit ở **giữa** lịch sử, đánh dấu nó là `edit` trong danh sách, làm như trên, rồi `git rebase --continue`.

## Đẩy nhánh đã viết lại

`force_push.sh`: nhánh đã có trên server, bạn gộp hai commit rồi đẩy.

@@out force_push.sh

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

@@out we_do.sh

## Tự làm (You Do)

Tạo một repo thử với vài commit nháp.

1. Bỏ hẳn commit `Add debug print` ở giữa, giữ commit sau nó. (`you_do.sh`)
2. Đổi thông điệp của commit thứ hai từ cuối bằng `reword`.
3. Đảo thứ tự hai commit cùng sửa một dòng. Điều gì xảy ra? Vì sao?

Bài 1:

@@out you_do.sh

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
=====QUIZ
# Quiz: Rebase tương tác

Trả lời mà không mở lại bài.

1. Trong danh sách của `rebase -i`, commit nào ở trên cùng?
2. `squash` và `fixup` khác nhau ở điểm nào?
3. Danh sách có `pick A`, `pick B`, `pick C`. Sửa thế nào để gộp C vào A và giữ B?
4. Vì sao `git push` thường bị từ chối sau khi rebase một nhánh đã push?
5. `--force-with-lease` bảo vệ bạn khỏi điều gì? Khi nào nó không còn bảo vệ được?
6. Viết hai lệnh để sửa lỗi nhỏ thuộc về commit `abc1234` đã cũ.
7. Bạn vừa commit chung hai việc không liên quan (chưa push). Tách thế nào?
8. Có nên `rebase -i` trên `main` của nhóm để lịch sử đẹp hơn không?

<details><summary>Đáp án gợi ý</summary>

1. Commit cũ nhất.
2. `squash` ghép cả hai thông điệp; `fixup` bỏ thông điệp của commit bị gộp.
3. `pick A`, `fixup C`, `pick B`.
4. Lịch sử mới không chứa các commit cũ mà server đang có.
5. Không đè lên commit mới mà bạn chưa thấy. Mất tác dụng nếu vừa `fetch` mà không xem.
6. `git commit --fixup abc1234`, rồi `git rebase --autosquash abc1234~1` (hoặc lên `main`).
7. `git reset HEAD~1`, rồi `add` và `commit` từng phần.
8. Không: mọi người đang dùng các commit đó.

</details>
