title: "Capstone: viết Git thu nhỏ và dạy lại rebase"
+ https://git-scm.com/book/en/v2/Git-Internals-Git-Objects  # object format check
+ https://git-scm.com/docs/git-rebase  # content check for the rebase demo

# Mục tiêu

Sau bài này, người học làm được:

1. Viết một chương trình tạo commit mà Git thật đọc được.
2. Dùng Git thật làm trọng tài để kiểm tra chương trình của mình.
3. Giải thích rebase cho người mới bằng một ví dụ chạy được.
4. Nhận ra chỗ mình chưa hiểu qua câu hỏi của người nghe.

# Giải thích

Bài 031 đến 033 mở từng phần của Git. Bài này ghép lại theo hai hướng: tự dựng, và tự giảng. Cả hai đều không cho phép bạn nói lướt.

## Vì sao tự dựng lại?

Đọc "tree là danh sách tên và mã" thì thấy dễ. Khi viết, bạn phải biết mã nằm ở dạng 20 byte hay 40 ký tự, các mục sắp thế nào, dòng đầu có gì. Git thật có lệnh `fsck` để nói bạn đúng hay sai.

## Phạm vi nhỏ có chủ ý

Bản thu nhỏ có ba lệnh: `init`, `commit`, `log`. Không có index (commit chụp cả thư mục), không nhánh thứ hai, không pack, không giữ quyền thực thi của file. Nói rõ phần bỏ qua cũng là một phần của việc giải thích.

# Ví dụ

## Ví dụ mẫu (I Do): Git trong khoảng 90 dòng

@@code mini_git.py

Những quyết định đáng chú ý:

1. `_write` băm loại, độ dài và nội dung, rồi nén và ghi. Đã có file thì thôi, vì cùng tên nghĩa là cùng nội dung.
2. `_write_tree` gọi chính nó cho thư mục con trước. Phải có mã của con thì mới viết được tree cha.
3. Trong tree, mã nằm ở dạng 20 byte (`bytes.fromhex`). Thư mục được sắp như thể tên có dấu `/` ở cuối, một chi tiết chỉ lộ ra khi so với Git thật.
4. `commit` chỉ dời nhánh ở bước cuối. Hỏng giữa chừng thì thừa vài đối tượng, lịch sử cũ không sao.
5. `log` lần theo dòng `parent`.

Cho Git thật đọc kết quả:

@@code demo.sh

@@out demo.sh

`fsck` không báo lỗi. Trong `test_mini_git.py`, mã tree còn được so với `git write-tree`, kể cả trường hợp có cả `a.txt` lẫn thư mục `a`.

## Cùng làm (We Do): giảng rebase trong năm phút

`rebase_demo.sh`:

@@code rebase_demo.sh

@@out rebase_demo.sh

Hoàn thành lời giảng:

```
Câu hỏi:     Vì sao sau rebase, push lại bị từ chối?
Tình huống:  Bạn làm nhánh feature. Trong lúc đó main có thêm commit.
Dự đoán:     Sau rebase, commit "add map" có còn là commit cũ không?
Con số:      ____
Giải thích:  ____   (gợi ý: commit chứa mã của cha)
Hiểu lầm:    ____
Kiểm tra:    ____
```

Đáp án tham khảo:

- **Con số**: cùng thay đổi (`same change: yes`), khác mã (`same commit id: no`).
- **Giải thích**: rebase chép từng commit lên gốc mới. Cha đổi nên mã đổi. Remote đang giữ bản cũ, và nhánh của bạn không còn chứa bản đó nên Git không cho đè.
- **Hiểu lầm**: "rebase dời commit". Bản cũ vẫn còn, tìm được bằng reflog. Vì vậy rebase nhánh người khác đang dùng thì họ sẽ có cả hai bản.
- **Kiểm tra**: "main không có commit mới, bạn rebase thì mã có đổi không?" Không, vì cha không đổi nên Git để nguyên.

## Tự làm (You Do)

Chọn một hướng:

1. **Dựng tiếp**: thêm lệnh `branch <tên>` và `switch <tên>` cho `mini_git.py`. `switch` chỉ cần đổi HEAD ở bước đầu. Sau đó ghi lại file từ tree. So với Git thật bằng `git status`.
2. **Dựng merge**: dùng `merge_files` của bài 033 để ghép hai nhánh, commit có hai dòng `parent`.
3. **Giảng**: chọn một câu hỏi của track (vì sao xóa nhánh không mất commit, vì sao merge cần ba bản) và giảng cho một người chưa biết. Ghi lại câu họ hỏi mà bạn không trả lời được ngay.

Tiêu chí tự chấm:

- Git thật chấp nhận kết quả (`git fsck`), hoặc ví dụ chạy hai lần ra cùng kết quả.
- Người nghe được dự đoán trước khi thấy kết quả.
- Phần bị bỏ qua được nói rõ.
- Câu hỏi cuối là một tình huống mới, không phải nhắc lại lời giảng.

# Lỗi hay gặp

## 1. Ghi mã trong tree bằng 40 ký tự

Chương trình của bạn tự đọc lại được nên tưởng đúng. Git thật thì báo tree hỏng. Sửa: kiểm tra với công cụ gốc, không chỉ với code đọc do mình viết. Một hiểu lầm nằm ở cả hàm ghi lẫn hàm đọc sẽ tự che nhau.

## 2. Dời nhánh trước khi ghi xong đối tượng

Mất điện giữa chừng thì nhánh trỏ tới commit không tồn tại. Sửa: ghi blob, tree, commit, rồi mới ghi ref. Git thật cũng theo thứ tự này. Đây cùng ý với nhật ký ghi trước ở `database/core` bài 034.

## 3. Giảng rebase bằng câu lệnh

"Gõ `git rebase main`, rồi `git push --force-with-lease`." Người nghe làm được đúng một lần, và hoảng khi kết quả khác đi. Sửa: giảng cái gì được tạo ra và cái gì còn lại, câu lệnh đến sau.

## 4. Nói "rebase nguy hiểm, đừng dùng"

Nói quá thì dễ nhớ và sai. Sửa: nói phạm vi. Nhánh chỉ mình bạn dùng thì rebase thoải mái; nhánh người khác đang dựa vào thì đừng.

# Tóm tắt

- Git là kho đối tượng cộng với vài con trỏ; 90 dòng Python đủ để tạo commit thật.
- Lấy công cụ gốc làm trọng tài cho bản tự viết.
- Ghi dữ liệu trước, dời con trỏ sau.
- Rebase tạo commit mới có cùng thay đổi; commit cũ vẫn còn.

Đây là bài cuối của `git/core`.
=====QUIZ
# Quiz: Git thu nhỏ và dạy lại

Trả lời mà không mở lại bài.

1. Kể theo thứ tự những gì `commit` của bản thu nhỏ ghi xuống đĩa.
2. Vì sao phải ghi tree của thư mục con trước tree cha?
3. Vì sao ref được ghi cuối cùng?
4. Chương trình của bạn ghi và đọc lại commit không lỗi. Vì sao vẫn chưa đủ để nói nó đúng?
5. Bản thu nhỏ bỏ qua index. Người dùng mất khả năng gì?
6. Giải thích trong hai câu vì sao push bị từ chối sau khi rebase nhánh đã push.
7. `patch-id` của commit trước và sau rebase giống nhau, mã commit thì khác. Mỗi con số nói lên điều gì?
8. Sửa lời khuyên "đừng bao giờ rebase" cho đúng.

<details><summary>Đáp án gợi ý</summary>

1. Blob của các file, tree từ dưới lên, commit trỏ tới tree gốc và cha, cuối cùng là ref của nhánh.
2. Tree cha chứa mã của tree con, mà mã chỉ có khi nội dung con đã xong.
3. Nếu hỏng giữa chừng, lịch sử cũ vẫn nguyên; chỉ thừa vài đối tượng không ai trỏ tới.
4. Cùng một hiểu lầm có thể nằm trong cả hàm ghi lẫn hàm đọc. Phải cho Git thật đọc, ví dụ `git fsck`.
5. Chọn chỉ một phần thay đổi để commit.
6. Rebase tạo commit mới vì cha đổi. Nhánh của bạn không còn chứa commit mà remote đang giữ, nên push thường sẽ làm mất nó.
7. `patch-id` tính từ nội dung thay đổi: cùng thay đổi. Mã commit gồm cả cha và thời gian: hai commit khác nhau.
8. Rebase thoải mái trên nhánh riêng; đừng rebase commit mà người khác đang dựa vào.

</details>
