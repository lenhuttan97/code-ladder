---
title: "Blame và bisect: commit nào gây ra lỗi?"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L0-beginner/003-history-and-diff
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git
  - https://git-scm.com/docs/git-bisect
video:
  youtube: null
  tiktok: null
---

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

```
$ bash total.sh 100 3
294
$ git log --oneline
bdd0485 Update notes 7
4f4d09e Update notes 6
7f1d569 Update notes 5
28570c9 Update notes 4
253aa09 Round prices
4ca8a17 Update notes 3
4873173 Update notes 2
dabd2cf Update notes 1
0f084e3 Add test
858ed53 Add total
$ git bisect start HEAD HEAD~8
Bisecting: 3 revisions left to test after this (roughly 2 steps)
[253aa09adc3d2e748d80fde9382121bebeef2172] Round prices
$ git bisect run bash test.sh
running 'bash' 'test.sh'
Bisecting: 1 revision left to test after this (roughly 1 step)
[4873173613b6a5ec993985751d27acda165efe62] Update notes 2
running 'bash' 'test.sh'
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[4ca8a1771e80087e27331dbfcaa3b9c4e59fdbf1] Update notes 3
running 'bash' 'test.sh'
253aa09adc3d2e748d80fde9382121bebeef2172 is the first bad commit
commit 253aa09adc3d2e748d80fde9382121bebeef2172
Author: Lan <lan@example.com>
Date:   Sun Mar 1 14:32:40 2026 +0700

    Round prices

 total.sh | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
bisect found first bad commit
$ git bisect reset
Previous HEAD position was 4ca8a17 Update notes 3
Switched to branch 'main'
```

- `git bisect start <hỏng> <tốt>`: khai báo hai đầu.
- `git bisect run <lệnh>`: Git tự chuyển commit, chạy lệnh, đọc mã thoát: 0 là tốt, khác 0 là hỏng.
- Kết quả: `Round prices is the first bad commit`, sau 3 lần thử cho 8 commit.
- `git bisect reset` đưa bạn về nơi ban đầu. Đừng quên.

### Làm bằng tay

Khi không có test tự động, bạn tự thử rồi trả lời `good` hoặc `bad` (`manual.sh`):

```
at 'Round prices' total is 294: git bisect bad
  Bisecting: 1 revision left to test after this (roughly 1 step)
at 'Update notes 2' total is 300: git bisect good
  Bisecting: 0 revisions left to test after this (roughly 0 steps)
at 'Update notes 3' total is 300: git bisect good
  253aa09adc3d2e748d80fde9382121bebeef2172 is the first bad commit
```

### Từ dòng code tới lý do

`blame.sh`: sau lỗi đó, có người thụt đầu dòng cả file.

```
$ git blame -s total.sh
ebd1819d 1)   price=$(($1 / 7 * 7))
ebd1819d 2)   quantity=$2
ebd1819d 3)   echo $((price * quantity))
$ git blame -s -w total.sh
253aa09a 1)   price=$(($1 / 7 * 7))
^858ed53 2)   quantity=$2
^858ed53 3)   echo $((price * quantity))
$ git log --oneline '-S/ 7' -- total.sh
253aa09 Round prices
$ git log --oneline -L1,1:total.sh -s
ebd1819 Indent file
253aa09 Round prices
858ed53 Add total
```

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

```
$ git log --oneline -Sretries -- config.txt
508319d Drop retries
2406ee7 Add config
$ git show --format=%s HEAD
Drop retries

diff --git a/config.txt b/config.txt
index 4a75f92..89cedfc 100644
--- a/config.txt
+++ b/config.txt
@@ -1,2 +1 @@
 timeout=5
-retries=3
```

Commit trên cùng là lần cuối cùng số lần xuất hiện thay đổi, tức là lúc nó bị xóa.

## Tự làm (You Do)

1. Ở vài commit, chương trình không chạy được nên không thử được. Mã thoát nào báo cho bisect **bỏ qua** commit đó? (`you_do.sh`)
2. Lịch sử có 500 commit. Tối đa cần thử mấy lần?
3. Viết một script kiểm tra cho lỗi "trang chủ mất tiêu đề" bằng `grep`, để dùng với `bisect run`.

Bài 1:

```
$ git bisect start HEAD HEAD~4
Bisecting: 1 revision left to test after this (roughly 1 step)
[8b8ed5944d55865d766552ee07b2f8d08220d40d] Style
There are only 'skip'ped commits left to test.
The first bad commit could be any of:
8b8ed5944d55865d766552ee07b2f8d08220d40d
b4484896f6d5a7203aae9f1974aeff946465a555
34e732a57304fbca79499ecfd47f6fc6dbd56d12
```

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
