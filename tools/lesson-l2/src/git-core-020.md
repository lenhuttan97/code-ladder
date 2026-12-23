title: Blame và bisect: commit nào gây ra lỗi?

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `git blame` để biết một dòng đến từ commit nào, và đọc lý do của nó.
2. Tìm commit thêm hoặc xóa một đoạn chữ bằng `git log -S`.
3. Dùng `git bisect` để tìm commit gây lỗi trong hàng trăm commit chỉ với vài bước.
4. Để bisect tự chạy bằng một lệnh test.

# Giải thích

Bài 003 dạy đọc `log` và `diff`. Bây giờ bạn có một lỗi: "tuần trước còn đúng, hôm nay sai". Lịch sử có câu trả lời, chỉ cần hỏi đúng lệnh.

| Bạn biết | Dùng |
|---|---|
| **dòng nào** sai | `git blame`: dòng này do commit nào viết? |
| **đoạn chữ** nào liên quan | `git log -S'chữ'`: commit nào thêm hoặc bớt nó? |
| chỉ biết **trước đúng, giờ sai** | `git bisect`: thử từng commit |

## Bisect: đoán số trong lịch sử

Có một commit tốt ở quá khứ, một commit hỏng ở hiện tại. Thử commit **chính giữa**: nếu tốt thì lỗi nằm ở nửa sau, nếu hỏng thì ở nửa trước. Mỗi lần bỏ đi một nửa, nên 1000 commit chỉ cần khoảng 10 lần thử.

Tên lệnh `blame` nghe nặng nề, nhưng mục đích là tìm **lý do**, không phải tìm người để trách. Commit đó có thể đang sửa một lỗi khác mà bạn chưa biết.

# Ví dụ

Lịch sử mẫu do `shop.sh` tạo: 10 commit, trong đó một commit làm hỏng phép tính tổng.

## Ví dụ mẫu (I Do)

### Bisect tự động

`100 × 3` phải là 300. `test.sh` trả về thành công khi đúng, thất bại khi sai (`demo.sh`):

@@out demo.sh

- `git bisect start <hỏng> <tốt>`: khai báo hai đầu.
- `git bisect run <lệnh>`: Git tự chuyển commit, chạy lệnh, đọc mã thoát: 0 là tốt, khác 0 là hỏng.
- Kết quả: `Round prices is the first bad commit`, sau 3 lần thử cho 8 commit.
- `git bisect reset` đưa bạn về nơi ban đầu. Đừng quên.

### Làm bằng tay

Khi không có test tự động, bạn tự thử rồi trả lời `good` hoặc `bad` (`manual.sh`):

@@out manual.sh

### Từ dòng code tới lý do

`blame.sh`: sau lỗi đó, có người thụt đầu dòng cả file.

@@out blame.sh

- Lần đầu, cả ba dòng đều mang tên commit `Indent file`. Vô dụng.
- `-w` bỏ qua thay đổi khoảng trắng, nên dòng đầu trỏ về đúng `Round prices`.
- `log -S'/ 7'` tìm commit làm **thay đổi số lần xuất hiện** của `/ 7`.
- `log -L1,1:total.sh` cho xem mọi commit từng đụng tới dòng 1.

Có id rồi thì đọc `git show <id>`: thông điệp, các file khác cùng đổi, và pull request của nó.

## Cùng làm (We Do): ai bỏ `retries`?

Cấu hình không còn dòng `retries`. `blame` không giúp được, vì dòng đó đâu còn để mà hỏi:

```bash
git log --oneline ____'retries' -- config.txt
git show ____
```

Gợi ý: kết quả có hai commit. Cái nào thêm, cái nào bớt?

Đáp án (`we_do.sh`):

@@out we_do.sh

Commit trên cùng là lần cuối cùng số lần xuất hiện thay đổi, tức là lúc nó bị xóa.

## Tự làm (You Do)

1. Ở vài commit, chương trình không chạy được nên không thử được. Mã thoát nào báo cho bisect **bỏ qua** commit đó? (`you_do.sh`)
2. Lịch sử có 500 commit. Tối đa cần thử mấy lần?
3. Viết một script kiểm tra cho lỗi "trang chủ mất tiêu đề" bằng `grep`, để dùng với `bisect run`.

Bài 1:

@@out you_do.sh

Mã **125** nghĩa là "không thử được". Ở đây có hai commit phải bỏ qua, nên Git chỉ khoanh được một nhóm ba commit thay vì chỉ đích danh. Đó là một lý do để giữ cho **mỗi** commit đều chạy được (bài 012). Bài 2: 9 lần. Bài 3: `grep -q '<title>' index.html`.

# Lỗi hay gặp

1. **Khai báo ngược tốt và hỏng.** Thứ tự là hỏng trước, tốt sau. Không chắc thì viết rời: `git bisect start`, `git bisect bad`, `git bisect good <id>`.
2. **Quên `git bisect reset`.** Bạn đang đứng ở một commit cũ, không trên nhánh nào. Commit lúc này dễ bị mất.
3. **Test nằm trong repo và chưa có ở commit cũ.** Git chuyển commit thì file test cũng biến mất. Đặt script ở **ngoài** repo, như `you_do.sh`.
4. **Test lúc đúng lúc sai.** Một câu trả lời sai là bisect đi nhầm nửa, và kết luận hoàn toàn sai. Chạy test nhiều lần trong script nếu cần.
5. **Dừng ở `blame`.** Commit gần nhất đụng vào dòng đó có thể chỉ là đổi tên biến. Đọc tiếp commit trước nó: `git blame <id>~1 -- file`.

# Tóm tắt

- `blame -w` cho biết commit cuối cùng sửa mỗi dòng.
- `log -S` tìm commit thêm hoặc xóa một đoạn chữ, kể cả thứ đã bị xóa.
- `bisect` chia đôi lịch sử; `bisect run` tự động hóa bằng mã thoát.
- 0 là tốt, 1 tới 127 là hỏng, riêng 125 là bỏ qua.
- Xong thì `bisect reset`.

Bài tiếp theo: `021-tags-and-releases`, đánh dấu những bản đã phát hành.
=====QUIZ
# Quiz: Blame và bisect

Trả lời mà không mở lại bài.

1. Chọn lệnh: (a) dòng 40 này ai viết và vì sao; (b) hàm `sendMail` biến mất từ lúc nào; (c) trang chủ chậm hẳn so với bản tháng trước.
2. Có 200 commit giữa bản tốt và bản hỏng. Cần thử khoảng mấy lần?
3. `git bisect run` hiểu kết quả của script dựa vào đâu? Mã 125 nghĩa là gì?
4. Vì sao thêm `-w` khi `blame`?
5. Đang bisect mà muốn dừng và về nhánh cũ. Dùng lệnh gì?
6. Vì sao nên đặt script kiểm tra ở ngoài repo?
7. `blame` chỉ ra commit "Format code". Làm gì tiếp theo?
8. Commit nhỏ và luôn chạy được giúp gì cho bisect?

<details><summary>Đáp án gợi ý</summary>

1. (a) `git blame` rồi `git show`; (b) `git log -S'sendMail'`; (c) `git bisect`.
2. Khoảng 8 (2⁸ = 256).
3. Mã thoát: 0 là tốt, khác 0 là hỏng; 125 là không thử được, bỏ qua.
4. Để bỏ qua commit chỉ đổi khoảng trắng.
5. `git bisect reset`.
6. Khi chuyển về commit cũ, file trong repo thay đổi hoặc biến mất.
7. Thử `-w`, hoặc `blame` tại commit cha: `git blame <id>~1 -- file`.
8. Không phải bỏ qua commit nào, và commit tìm được đủ nhỏ để thấy ngay nguyên nhân.

</details>
