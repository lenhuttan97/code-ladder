title: "Bên trong B-tree: vì sao vài lần đọc là đủ cho một tỷ hàng"
+ https://sqlite.org/fileformat2.html  # b-tree page types, page header
+ https://www.postgresql.org/docs/current/btree.html  # leaf links, page split

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ một B-tree nhỏ và chỉ đường đi khi tìm một khóa.
2. Mô tả việc tách trang (page split) khi chèn vào một trang đầy.
3. Ước lượng số tầng của cây từ số hàng và số khóa mỗi trang.
4. Giải thích vì sao truy vấn khoảng rẻ hơn nhiều lần tra riêng lẻ.

# Giải thích

Bài 018 tạo index, bài 026 đọc `SEARCH` trong kế hoạch truy vấn. Cả hai coi index như hộp đen: đưa khóa vào, hàng hiện ra. Bài này mở hộp đó, để bạn đoán được khi nào index nhanh và khi nào nó phình to.

## Ổ đĩa đọc theo trang

Cơ sở dữ liệu không đọc từng hàng từ đĩa. Nó đọc cả **trang** (page), một khối có kích thước cố định: SQLite mặc định 4 KB, PostgreSQL 8 KB, InnoDB của MySQL 16 KB. Vì vậy chi phí được đếm bằng số trang phải đọc.

Cây nhị phân có mỗi nút một khóa, nên một triệu khóa cần khoảng 20 bước, mỗi bước có thể là một trang khác. **B-tree** nhét hàng trăm khóa vào một trang. Cây vì thế rất thấp.

## Hai loại trang

- **Trang trong** (inner page) chứa khóa phân cách và con trỏ tới trang con. Nó chỉ để dẫn đường.
- **Trang lá** (leaf page) chứa các khóa thật, đã sắp thứ tự, kèm hàng hoặc địa chỉ của hàng.

Kiểu cây để toàn bộ dữ liệu ở lá có tên riêng là **B+tree**. Các cơ sở dữ liệu quen gọi chung là B-tree.

## Tách trang

Chèn vào trang đầy thì trang bị **tách** đôi: nửa sau chuyển sang trang mới, và khóa đầu của trang mới được báo lên trang cha. Nếu trang cha cũng đầy, nó lại tách. Khi gốc tách, cây cao thêm một tầng. Cây mọc từ gốc lên, nên mọi lá luôn ở cùng độ sâu.

## Lá nối với nhau

Mỗi lá trong PostgreSQL và InnoDB giữ liên kết tới lá kế bên. Tìm khoảng chỉ cần đi từ gốc xuống một lần, rồi đi ngang. SQLite không lưu liên kết này; nó quay lại trang cha đang giữ sẵn trong bộ nhớ để tìm lá kế tiếp. Hiệu quả gần như nhau.

# Ví dụ

`btree.py` là một B+tree chạy được, khoảng 80 dòng. Hai hàm quan trọng nhất là chèn và tách trang. Các ví dụ dùng trang chứa tối đa 4 khóa để vẽ được ra giấy.

## Ví dụ mẫu (I Do): chèn rồi tìm

```python
    def _split(self, page):
        self.splits += 1
        middle = len(page.keys) // 2
        separator = page.keys[middle]
        if page.is_leaf:
            right = Page(page.keys[middle:])
            right.next_leaf, page.next_leaf = page.next_leaf, right
        else:
            right = Page(page.keys[middle + 1:], page.children[middle + 1:])
            page.children = page.children[:middle + 1]
        page.keys = page.keys[:middle]
        return separator, right
```

Lá và trang trong tách hơi khác nhau:

- Lá giữ lại khóa phân cách (`middle:`), vì khóa đó gắn với dữ liệu thật.
- Trang trong đẩy hẳn khóa phân cách lên cha (`middle + 1:`), vì nó chỉ dùng để dẫn đường.

Chạy `demo.py`:

@@code demo.py

@@out demo.py

Đọc từng bước:

1. Bốn khóa đầu vừa một trang. Trang đó vừa là gốc vừa là lá.
2. Chèn 25 thì trang có 5 khóa, quá sức chứa. Nó tách thành `[10, 20]` và `[25, 30, 40]`. Số 25 được báo lên gốc mới. Số 25 xuất hiện hai lần: ở gốc để dẫn đường, ở lá để giữ dữ liệu.
3. Tìm 55: ở gốc `[25, 40, 60, 70]`, 55 nằm giữa 40 và 60, nên xuống trang con thứ ba. Tổng cộng 2 trang.
4. Tìm khoảng 35–60: xuống lá chứa 35 mất 2 trang, rồi đi ngang thêm 2 lá. Bảy khóa mà chỉ đọc 4 trang.

## Cây cao bao nhiêu?

Giả sử mỗi lá chứa 100 hàng và mỗi trang trong trỏ tới 400 trang con (`height.py`):

@@func height.py height

@@out height.py

Mỗi tầng nhân sức chứa lên 400 lần. Đi từ 100 triệu lên một tỷ hàng mà cây không cao thêm tầng nào. Gốc và các trang trong thường nằm sẵn trong bộ nhớ đệm, nên một lần tra thường chỉ đọc đĩa một hai lần.

## Nhìn cây thật trong file SQLite

Con số trên có thực tế không? File SQLite là một dãy trang liên tiếp, và byte đầu của mỗi trang B-tree cho biết loại trang. `sqlite_pages.py` tạo bảng 100 000 hàng rồi đếm:

@@code sqlite_pages.py

@@out sqlite_pages.py

Hơn 2200 lá chỉ cần 7 trang trong để dẫn đường. Bảy trang là 28 KB, giữ trong bộ nhớ thoải mái. Script bỏ qua trang đầu tiên của file, vì trang đó có thêm phần đầu file dài 100 byte.

## Cùng làm (We Do): chèn 65 vào cây

Lá `[60, 62, 64, 66]` đã đầy, cha của nó là `[60, 80]`. Chèn 65. Điền vào chỗ trống:

```
1. Sau khi chèn, lá tạm thời là  [60, 62, 64, 65, 66]
2. middle = 5 // 2 = 2, nên khóa phân cách là  ____
3. Lá trái: ____          Lá phải: ____
4. Trang cha thành: ____
```

Gợi ý: khóa phân cách có ở lại lá phải không? Trang cha còn chỗ không?

Đáp án: khóa phân cách là 64; lá trái `[60, 62]`, lá phải `[64, 65, 66]`; cha thành `[60, 64, 80]`. Cha có 3 khóa, chưa quá 4, nên việc tách dừng ở đây. Phần lớn lần chèn không tách trang nào, và khi có tách thì hiếm khi lan tới gốc.

## Tự làm (You Do)

Làm trên giấy trước, rồi so với `you_do.py`.

1. Trang chứa tối đa 2 khóa. Chèn lần lượt 1 đến 7. Những lần chèn nào gây tách trang?
2. Bảng một triệu hàng, 100 hàng mỗi lá, 400 con mỗi trang trong. Lấy 1000 hàng có khóa liền nhau: tra riêng 1000 lần thì đọc bao nhiêu trang? Đọc một khoảng thì bao nhiêu?
3. Cây 3 tầng với cùng thông số chứa được tối đa bao nhiêu hàng?

@@code you_do.py

@@out you_do.py

Bài 2 cho thấy khác biệt lớn: 3000 trang so với 12 trang.

# Lỗi hay gặp

## 1. "Khóa tăng dần luôn cho cây gọn, khóa ngẫu nhiên luôn làm cây phình"

`misconception_random_keys.py` chèn cùng 20 000 khóa theo hai thứ tự, vào cây nhỏ của ta và vào SQLite:

@@out misconception_random_keys.py

Cây của ta cho kết quả ngược với lời truyền miệng: khóa tăng dần tốn **nhiều** lá hơn. Luôn tách ở giữa thì nửa trái bị bỏ lại vơi một nửa, và không khóa nào quay lại lấp chỗ đó.

Trong SQLite thì khóa tăng dần gọn hơn, nhưng chỉ khoảng 11%. SQLite có xử lý riêng khi chèn vào cuối bảng: để trang cũ đầy và mở trang mới. Với khóa ngẫu nhiên, nó chia lại hàng với các trang bên cạnh trước khi mở trang mới, nên cũng không phình nhiều. PostgreSQL và InnoDB có cách xử lý riêng của chúng, và con số sẽ khác.

Vậy độ gọn phụ thuộc vào cách sản phẩm tách trang, không phải tính chất tự có của B-tree. Khóa ngẫu nhiên có một cái giá khác thường đáng lo hơn: mỗi lần chèn rơi vào một lá khác nhau, nên bộ nhớ đệm phải giữ gần như cả index.

## 2. "Một triệu hàng thì phải khoảng 20 lần đọc đĩa"

Con số 20 là log cơ số 2, đúng với cây nhị phân. B-tree rẽ hàng trăm nhánh mỗi trang, nên chỉ có 3 tầng. Sửa: đếm bằng trang, dùng cơ số là số con của một trang.

## 3. "Xóa nửa bảng thì file nhỏ đi một nửa"

Xóa hàng để lại chỗ trống trong trang. Chỗ đó được dùng lại cho lần chèn sau, còn file thường giữ nguyên kích thước. Muốn trả chỗ cho hệ điều hành phải dựng lại bảng, như `VACUUM` của SQLite hoặc `VACUUM FULL` của PostgreSQL (lệnh sau khóa bảng trong lúc chạy).

## 4. Đánh index cho cột rất dài mà không nghĩ tới sức chứa

Khóa càng dài thì mỗi trang chứa càng ít, cây càng cao và index càng to. UUID dạng chuỗi dài 36 byte; dạng nhị phân chỉ 16 byte. Sửa: dùng kiểu gọn nhất biểu diễn đúng dữ liệu.

# Tóm tắt

- Chi phí của index tính bằng số trang phải đọc.
- Trang trong dẫn đường, trang lá giữ dữ liệu đã sắp.
- Trang đầy thì tách đôi và báo một khóa lên cha; cây mọc từ gốc nên mọi lá cùng độ sâu.
- Mỗi trang rẽ hàng trăm nhánh, nên một tỷ hàng chỉ cần khoảng 4 tầng.
- Truy vấn khoảng đi xuống một lần rồi đi ngang qua các lá.

Bài tiếp theo: `034-mvcc-wal-concepts`, làm sao đọc và ghi cùng lúc mà không mất dữ liệu.
=====QUIZ
# Quiz: Bên trong B-tree

Trả lời mà không mở lại bài.

1. Vì sao cơ sở dữ liệu đếm chi phí bằng số trang, không phải số hàng?
2. Trang trong và trang lá chứa những gì khác nhau?
3. Mỗi trang tối đa 4 khóa. Lá `[3, 5, 8, 9]` nhận thêm khóa 6. Viết hai lá sau khi tách (tách ở vị trí `5 // 2`) và khóa được báo lên cha.
4. Vì sao mọi lá của B-tree luôn ở cùng độ sâu?
5. Mỗi lá chứa 50 hàng, mỗi trang trong có 200 con. Bảng 2 triệu hàng cần mấy tầng?
6. Kể lại các bước đọc trang khi chạy `WHERE id BETWEEN 1000 AND 1200`.
7. Một đồng nghiệp nói: "B-tree thuần luôn gọn khi chèn khóa tăng dần." Thí nghiệm nào bác bỏ câu này, và SQLite làm gì để bảng vẫn gọn?
8. Bạn xóa 60% số hàng của một bảng nhưng file không nhỏ đi. Chuyện gì xảy ra với chỗ trống?
9. Đổi khóa chính từ số nguyên 8 byte sang chuỗi UUID 36 byte. Chiều cao cây và bộ nhớ đệm bị ảnh hưởng thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Đĩa và bộ nhớ đệm làm việc theo trang. Đọc một hàng hay cả trăm hàng trong cùng trang tốn một lần đọc như nhau.
2. Trang trong: khóa phân cách và con trỏ tới trang con. Trang lá: khóa thật đã sắp, kèm hàng hoặc địa chỉ hàng.
3. Tạm thời `[3, 5, 6, 8, 9]`, khóa phân cách 6. Lá trái `[3, 5]`, lá phải `[6, 8, 9]`. Sai thường gặp: bỏ 6 khỏi lá phải, làm mất dữ liệu.
4. Cây chỉ cao thêm khi gốc tách, và lúc đó mọi lá cùng xuống thêm một tầng.
5. 40 000 lá, 200 trang trong, 1 gốc: 3 tầng. Sai thường gặp: lấy log cơ số 2 ra khoảng 21.
6. Từ gốc xuống lá chứa 1000, đọc các khóa trong lá, sang lá kế bên cho tới khi gặp khóa lớn hơn 1200. Chỉ đi xuống một lần.
7. Cây nhỏ luôn tách ở giữa: khóa tăng dần để lại các lá vơi một nửa. SQLite xử lý riêng việc chèn ở cuối, để trang cũ đầy và mở trang mới.
8. Chỗ trống nằm lại trong các trang và được dùng cho lần chèn sau. Muốn thu nhỏ file phải dựng lại bảng.
9. Mỗi trang chứa ít khóa hơn, nên có nhiều trang hơn, cây có thể cao thêm và bộ nhớ đệm giữ được ít khóa hơn.

</details>
