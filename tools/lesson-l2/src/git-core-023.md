title: Mini-project: cứu một repo hỏng
+ https://git-scm.com/docs/git-bisect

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

@@out look.sh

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

@@code verify.sh

Một vài gợi ý, chỉ đọc khi bí:

- Reflog có dòng ghi lúc commit `Add coupon`.
- Bisect cần một commit tốt. Tag nào đã được xác nhận là tốt?
- Commit gây lỗi nằm **trước** `Add address`, mà `Add address` đã có người dùng. Vậy `reset` hay `revert`?

### Lời giải

`solution.sh`, chạy từ đầu tới cuối:

@@out solution.sh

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
=====QUIZ
# Quiz: Cứu repo

Trả lời mà không mở lại bài.

1. Bốn bước của quy trình cứu hộ là gì? Vì sao không sửa ngay?
2. `git branch backup` tốn bao nhiêu dung lượng, và cứu được bạn thế nào?
3. Hai commit chưa push nằm nhầm trên `main`. Vì sao ở đây được dùng `reset`?
4. Commit gây lỗi đã có người dùng. Vì sao không `rebase -i` để bỏ nó?
5. Viết điều kiện kiểm tra cho `bisect run` khi lỗi là "tổng của 100 và 3 phải là 300".
6. Tìm lại nhánh đã xóa ba ngày trước, không nhớ id. Các bước?
7. Đồng nghiệp đề nghị clone lại từ GitHub cho sạch. Trong bốn vấn đề, cái nào sẽ mất vĩnh viễn nếu xóa thư mục cũ?
8. Vì sao viết `verify.sh` thay vì chỉ nhìn `git log`?

<details><summary>Đáp án gợi ý</summary>

1. Nhìn, tạo đường lùi, sửa từng việc, kiểm tra. Lệnh vội có thể làm mất thêm và làm rối reflog.
2. Gần như không: chỉ là một cái tên. `git reset --hard backup` đưa về ban đầu.
3. Chưa ai khác có hai commit đó.
4. Mọi commit phía sau đổi id, và mọi người phải xử lý lịch sử mới. `revert` chỉ thêm một commit.
5. `[[ "$(bash total.sh 100 3)" == 300 ]]`.
6. `git reflog`, tìm dòng `commit:` hoặc `checkout: moving from <nhánh>`, rồi `git branch <tên> <id>`.
7. Nhánh `coupon`, stash và hai commit `loyalty`: tất cả chỉ có trên máy này.
8. Kiểm tra được đủ mọi điều kiện, lặp lại được, và không bỏ sót.

</details>
