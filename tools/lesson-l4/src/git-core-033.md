title: "Bên trong merge: ba bản, một quy tắc"
+ https://git-scm.com/docs/git-merge-tree
+ https://git-scm.com/docs/git-merge-base
+ https://git-scm.com/docs/git-merge  # stages in the index, conflictStyle

# Mục tiêu

Sau bài này, người học làm được:

1. Tìm merge base và giải thích vì sao cần nó.
2. Dự đoán kết quả merge của từng dòng bằng một quy tắc.
3. Đọc ba phiên bản của file xung đột từ index.
4. Nêu hai tình huống merge "thành công" mà kết quả vẫn sai.

# Giải thích

Bài 010 dạy cách sửa xung đột. Bài này trả lời câu trước đó: làm sao Git biết chỗ nào tự ghép được, chỗ nào phải hỏi bạn?

## Hai bản là không đủ

`main` có dòng `tea 10`, `feature` có dòng `tea 12`. Ai đã sửa? Chỉ nhìn hai bản thì không biết. Cần bản thứ ba: tổ tiên chung gần nhất của hai nhánh, gọi là **merge base**.

## Một quy tắc

Với mỗi chỗ, so cả hai bên với gốc:

- Chỉ một bên đổi: lấy bên đổi.
- Cả hai đổi giống nhau: lấy thay đổi đó.
- Cả hai đổi khác nhau: **xung đột**.

Đây là **merge ba chiều** (three-way merge). Git áp dụng quy tắc cho danh sách file trước, rồi cho từng đoạn bên trong những file cả hai bên cùng sửa.

## Chiến lược `ort`

`ort` là chiến lược mặc định khi merge hai nhánh. Nó thêm hai việc quanh quy tắc trên: nhận ra file đổi tên, và xử lý trường hợp có nhiều merge base. Nó làm trong bộ nhớ, chưa đụng tới thư mục làm việc cho tới khi có kết quả.

# Ví dụ

## Ví dụ mẫu (I Do): hai người sửa hai dòng

@@code three_way.sh

@@out three_way.sh

Ba cột là gốc, `main`, `feature`. Đi từng dòng:

1. `tea`: `main` giống gốc, `feature` đổi thành 12. Lấy 12.
2. `milk`, `coffee`, `cake`: không ai đổi.
3. `juice`: `feature` giống gốc, `main` đổi thành 28. Lấy 28.

Commit merge có hai cha. Lần merge sau, Git tìm được merge base mới hơn nhờ hai đường nối đó.

Quy tắc viết bằng Python, áp dụng cho cả file (`merge3.py`):

@@code merge3.py

@@code demo.py

@@out demo.py

`old` bị `ours` xóa, `theirs` để nguyên, nên việc xóa thắng. `phone` bị hai bên đổi khác nhau nên xung đột.

## Khi xung đột, index giữ cả ba bản

@@code stages.sh

@@out stages.sh

Bài 032 nói mỗi đường dẫn có một bản trong index. Lúc xung đột, có tới ba: số 1 là gốc, 2 là bên mình, 3 là bên kia. `git add` xóa cả ba và đặt lại một bản số 0, nên nó có nghĩa "đã giải quyết xong".

`zdiff3` cho hiện cả bản gốc giữa hai dấu `|||||||` và `=======`. Thấy gốc là 10 thì biết cả hai cùng tăng giá, dễ quyết định hơn nhiều.

## Thử merge mà không đụng gì

`dry_run.sh` dùng `git merge-tree`, lệnh tính kết quả merge mà không đổi file, index hay nhánh:

@@code dry_run.sh

@@out dry_run.sh

Máy chủ có thể dùng cách này để biết một pull request còn merge được không.

## Cùng làm (We Do): điền kết quả

| Dòng | Gốc | main | feature | Kết quả |
|---|---|---|---|---|
| 1 | a | a | b | ____ |
| 2 | a | b | b | ____ |
| 3 | a | b | c | ____ |
| 4 | a | (xóa) | a | ____ |
| 5 | a | (xóa) | b | ____ |

Đáp án: b; b; xung đột; xóa; xung đột (một bên xóa, một bên sửa).

Các dòng ở đây được coi là cách xa nhau. Trong file thật, hai thay đổi nằm sát nhau sẽ bị gộp vào cùng một đoạn và báo xung đột, dù ở hai dòng khác nhau.

## Tự làm (You Do)

1. Trong một repo của bạn, chạy `git merge-base main <nhánh>` rồi `git diff $(git merge-base main <nhánh>) <nhánh>`. So với `git diff main...<nhánh>`.
2. Thêm test cho `merge_files`: hai bên cùng thêm một file mới với nội dung khác nhau.
3. Hai nhánh merge chéo lẫn nhau. Có mấy merge base? Dựng lại bằng script.

Lời giải: (1) Hai lệnh cho cùng kết quả; ba dấu chấm nghĩa là "so với merge base", và pull request hiển thị theo kiểu này. (2) Gốc là `None`, hai bên khác nhau, nên xung đột. (3) Có hai (`criss_cross.sh`):

@@code criss_cross.sh

@@out criss_cross.sh

Khi đó `ort` merge các gốc với nhau thành một gốc ảo, rồi dùng nó làm gốc.

# Lỗi hay gặp

## 1. "Không xung đột nghĩa là đúng"

`misconception_silent.sh`: một nhánh đổi tên hàm, nhánh kia thêm file gọi tên cũ.

@@code misconception_silent.sh

@@out misconception_silent.sh

Vì sao: hai bên sửa hai file khác nhau, nên theo quy tắc thì không có xung đột. Git so chữ, không hiểu chương trình. Sửa: chạy test **sau** merge. Bài 027 bắt buộc nhánh phải cập nhật với `main` trước khi merge cũng vì lý do này.

## 2. Revert một merge rồi merge lại

`misconception_revert.sh`:

@@out misconception_revert.sh

Vì sao: `revert` thêm một commit xóa thay đổi, nhưng lịch sử vẫn ghi nhánh đã được merge. Merge base giờ là đầu của `feature`, nên không còn gì để ghép. Sửa: revert chính commit revert đó, rồi merge phần sửa mới.

## 3. Dùng `-X ours` để hết xung đột

`-X ours` chọn bản của mình ở **mọi** chỗ xung đột, và thay đổi của người kia biến mất không một lời báo. Khác nữa, `-s ours` bỏ toàn bộ nội dung nhánh kia. Chỉ dùng khi bạn đã đọc và chắc chắn muốn bỏ.

## 4. Để nhánh sống quá lâu

Merge base càng cũ thì càng nhiều chỗ cả hai bên đều đã đổi. Sửa: merge `main` vào nhánh thường xuyên, hoặc chia việc nhỏ hơn (bài 024).

# Tóm tắt

- Merge cần ba bản: gốc chung, bên mình, bên kia.
- Một bên đổi thì lấy bên đó; hai bên đổi khác nhau thì xung đột.
- Index giữ ba bản ở mức 1, 2, 3 cho tới khi `git add`.
- Git ghép chữ, không ghép ý nghĩa: luôn chạy test sau merge.
- Revert một merge không xóa việc "đã merge" khỏi lịch sử.

Bài tiếp theo: `034-packfiles-performance`, hàng nghìn ảnh chụp nằm gọn trong vài MB bằng cách nào.
=====QUIZ
# Quiz: Bên trong merge

Trả lời mà không mở lại bài.

1. Vì sao chỉ có hai phiên bản thì không merge tự động được?
2. Phát biểu quy tắc merge ba chiều bằng ba gạch đầu dòng.
3. Gốc `x`, main `y`, feature `y`. Kết quả? Có xung đột không?
4. Main xóa file, feature sửa file đó. Git làm gì?
5. Trong lúc xung đột, `git show :2:menu.txt` cho gì? Còn `:1:`?
6. Merge không xung đột nhưng chương trình hỏng. Kể một tình huống và cách phát hiện.
7. Bạn revert một commit merge, sửa lỗi trên nhánh rồi merge lại. Vì sao phần lớn thay đổi của nhánh không quay lại?
8. `-X ours` khác `-s ours` thế nào?
9. Pull request hiển thị `main...feature`. Ba dấu chấm so với phiên bản nào của main?

<details><summary>Đáp án gợi ý</summary>

1. Thấy hai bên khác nhau nhưng không biết bên nào đã đổi. Cần gốc chung.
2. Một bên đổi: lấy bên đó. Hai bên đổi giống nhau: lấy thay đổi đó. Hai bên đổi khác nhau: xung đột.
3. `y`, không xung đột.
4. Báo xung đột (modify/delete) và để bạn chọn.
5. `:2:` là bản của nhánh hiện tại, `:1:` là bản ở merge base.
6. Một bên đổi tên hàm, bên kia thêm chỗ gọi tên cũ. Chạy test trên kết quả merge.
7. Lịch sử vẫn ghi nhánh đã merge, nên merge base là đầu cũ của nhánh; chỉ commit mới được ghép. Phải revert commit revert.
8. `-X ours` chỉ chọn bên mình ở chỗ xung đột. `-s ours` bỏ toàn bộ thay đổi của bên kia.
9. Với merge base của hai nhánh, không phải đầu mới nhất của main.

</details>
