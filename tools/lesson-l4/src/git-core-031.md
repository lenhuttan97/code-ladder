title: "Blob, tree, commit: tự tạo một commit không dùng git commit"
+ https://git-scm.com/docs/git-hash-object
+ https://git-scm.com/docs/git-commit-tree

# Mục tiêu

Sau bài này, người học làm được:

1. Mở thư mục `.git/objects` và đọc nội dung một đối tượng.
2. Phân biệt blob, tree, commit và nói cái nào giữ tên file.
3. Tạo một commit bằng lệnh cấp thấp.
4. Giải thích vì sao sửa một commit cũ làm đổi mã của mọi commit sau nó.

# Giải thích

Bài 019 cứu commit đã mất bằng `reflog`. Vì sao cứu được? Vì Git gần như chỉ thêm, hiếm khi xóa. Để thấy điều đó, ta mở kho của Git ra xem.

## Git là một kho tra theo nội dung

Mọi thứ Git lưu là **đối tượng** (object). Tên của đối tượng là mã băm của chính nội dung nó. Cùng nội dung thì cùng tên, nên không bao giờ lưu hai lần. Đổi một byte thì ra tên khác.

## Ba loại đối tượng chính

- **Blob**: nội dung một file. Không có tên file, không có đường dẫn.
- **Tree**: một thư mục. Mỗi dòng gồm quyền, loại, mã và **tên**.
- **Commit**: trỏ tới một tree, tới commit cha, kèm tác giả, thời gian, thông điệp.

(Loại thứ tư là tag có chú thích, sẽ gặp ở bài 032.)

Commit trỏ tới ảnh chụp **toàn bộ** thư mục, không phải danh sách thay đổi. `git diff` tính ra thay đổi bằng cách so hai ảnh chụp.

# Ví dụ

Các script trong `code/` chạy trong một repo tạm. `lib.sh` đặt sẵn tác giả và thời gian để mã băm không đổi giữa các lần chạy.

## Ví dụ mẫu (I Do): từ nội dung tới commit

Trước hết, lưu một blob (`blob.sh`):

@@out blob.sh

Hai ký tự đầu của mã là tên thư mục, 38 ký tự còn lại là tên file. File được nén bằng zlib nên phải đọc qua `cat-file`.

Giờ tạo trọn một commit (`by_hand.sh`):

@@code by_hand.sh

@@out by_hand.sh

Từng bước và lý do:

1. `hash-object -w` lưu nội dung. Chưa ai biết nó tên `menu.txt`.
2. `update-index` ghi vào index: "mã này nằm ở đường dẫn `menu.txt`". `git add` làm hai bước này cùng lúc.
3. `write-tree` biến index thành tree. Tên file xuất hiện ở đây.
4. `commit-tree` tạo commit trỏ tới tree. Chưa nhánh nào biết commit này.
5. `update-ref` cho `main` trỏ tới nó. Giờ `git log` mới thấy.

`git commit` gộp bước 3, 4 và 5.

## Mã băm được tính thế nào?

Git băm thêm một dòng đầu gồm loại và độ dài (`sha.py`):

@@code sha.py

@@out sha.py

Dòng đầu khớp với mã blob ở trên. Repo mặc định dùng SHA-1; Git cũng hỗ trợ SHA-256 qua `git init --object-format=sha256`.

## Commit thứ hai tốn bao nhiêu chỗ?

`reuse.sh` sửa một file, giữ nguyên thư mục `docs`:

@@out reuse.sh

Mã của `docs` không đổi, nên commit thứ hai trỏ lại tree cũ. Chỉ có một blob, một tree gốc và một commit là mới. "Chụp toàn bộ" nghe tốn kém nhưng phần không đổi được dùng lại.

## Cùng làm (We Do): lần theo dây chuyền

Commit C1 rồi C2 (cha là C1). Bạn sửa thông điệp của C1. Điền "đổi" hoặc "giữ nguyên":

```
Mã blob của các file:   ____
Mã tree của C1:         ____
Mã của C1:              ____   vì ____
Mã của C2:              ____   vì ____
```

Đáp án: blob và tree giữ nguyên, vì nội dung file không đổi. Mã C1 đổi, vì thông điệp nằm trong commit. Mã C2 đổi, vì nội dung của nó có dòng `parent` chứa mã C1. Cứ thế tới commit cuối. Đây là lý do rebase viết lại cả chuỗi commit phía sau.

## Tự làm (You Do)

1. Tạo `a.txt` và `b.txt` cùng nội dung rồi `git add`. Có bao nhiêu blob?
2. Tạo commit thứ hai bằng tay, có `-p` trỏ tới commit đầu.
3. Trong một repo thật của bạn, bắt đầu từ `git cat-file -p HEAD`, lần xuống tới nội dung của một file nằm trong thư mục con.

Lời giải bài 1 và 2 (`you_do.sh`):

@@code you_do.sh

@@out you_do.sh

Bài 1: chỉ một blob. Hai tên file nằm trong tree và cùng trỏ tới nó.

# Lỗi hay gặp

## 1. "Git lưu việc đổi tên file"

`misconception_rename.sh`:

@@out misconception_rename.sh

Vì sao: hai tree có cùng mã blob, chỉ khác tên. Không chỗ nào ghi "đổi tên". Dòng `menu.txt => drinks.txt` do lệnh hiển thị **đoán** ra khi thấy nội dung giống nhau. Vì vậy đổi tên kèm sửa nhiều trong cùng commit có thể khiến Git không nhận ra. Sửa: đổi tên trong một commit riêng.

## 2. "`--amend` sửa commit tại chỗ"

`misconception_amend.sh`:

@@out misconception_amend.sh

Vì sao: đối tượng không sửa được, vì tên gắn với nội dung. Git tạo commit mới và dời nhánh sang. Commit cũ vẫn đọc được bằng mã. Nếu đã push commit cũ, người khác vẫn đang giữ nó.

## 3. "Commit lưu diff"

Commit trỏ tới ảnh chụp đầy đủ. Vì vậy `git checkout` một commit cũ không phải áp dụng lại hàng nghìn bản vá. Bài 034 nói về pack, nơi Git có lưu phần chênh lệch để tiết kiệm chỗ; đó là cách nén, không phải mô hình dữ liệu.

## 4. "Xóa file rồi commit là bí mật đã biến mất"

Blob chứa bí mật vẫn nằm trong kho và mọi bản clone. Bài 028 nói cách xử lý: thu hồi khóa trước.

# Tóm tắt

- Tên đối tượng là mã băm của loại, độ dài và nội dung.
- Blob giữ nội dung, tree giữ tên và cấu trúc, commit giữ ảnh chụp và lịch sử.
- Đối tượng không bao giờ bị sửa; "sửa" nghĩa là tạo cái mới.
- Mã của commit phụ thuộc vào cha, nên sửa một commit làm đổi mọi commit sau.

Bài tiếp theo: `032-refs-and-head`, thứ duy nhất thật sự di chuyển trong Git.
=====QUIZ
# Quiz: Blob, tree, commit

Trả lời mà không mở lại bài.

1. Blob, tree và commit, mỗi loại chứa gì?
2. Tên file nằm ở loại đối tượng nào? Làm sao chứng minh?
3. Hai file khác tên nhưng cùng nội dung tạo ra mấy blob?
4. Sắp xếp các lệnh theo đúng thứ tự để có một commit: `commit-tree`, `update-ref`, `hash-object -w`, `write-tree`, `update-index`.
5. Bạn đổi thông điệp của commit cách đây 5 commit. Bao nhiêu commit đổi mã? Vì sao?
6. `git show` báo `menu.txt => drinks.txt`. Git lấy thông tin đó ở đâu?
7. Repo có 1000 file, commit chỉ sửa một file ở thư mục gốc. Có bao nhiêu blob và tree mới?
8. Vì sao vẫn tìm lại được commit cũ sau `git commit --amend`?

<details><summary>Đáp án gợi ý</summary>

1. Blob: nội dung file. Tree: danh sách quyền, loại, mã, tên. Commit: mã tree, commit cha, tác giả, thời gian, thông điệp.
2. Trong tree. Đổi tên file thì mã blob giữ nguyên, chỉ tree đổi.
3. Một.
4. `hash-object -w`, `update-index`, `write-tree`, `commit-tree`, `update-ref`.
5. 6 commit nếu tính cả commit đó: mỗi commit chứa mã của cha nên thay đổi lan tới commit mới nhất.
6. Nó đoán lúc hiển thị, bằng cách so nội dung giữa hai ảnh chụp. Sai thường gặp: nghĩ commit có ghi việc đổi tên.
7. Một blob và một tree gốc. Các thư mục con dùng lại tree cũ.
8. Amend tạo commit mới và dời nhánh. Đối tượng cũ vẫn nằm trong kho cho tới khi bị dọn.

</details>
