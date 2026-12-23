title: "MVCC và WAL: đọc không chờ ghi, sập nguồn không mất dữ liệu"
+ https://www.postgresql.org/docs/current/mvcc-intro.html
+ https://www.postgresql.org/docs/current/wal-intro.html
+ https://www.postgresql.org/docs/current/routine-vacuuming.html  # old row versions and VACUUM

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao người đọc không phải chờ người ghi khi có nhiều phiên bản của một hàng.
2. Chỉ ra một giao dịch thấy phiên bản nào, dựa vào ảnh chụp của nó.
3. Phục hồi dữ liệu sau khi sập bằng cách đọc nhật ký.
4. Nêu cái giá của hai kỹ thuật: phiên bản cũ phải dọn, dữ liệu phải ghi hai lần.

# Giải thích

Bài 027 cho thấy các mức cô lập khác nhau thế nào khi nhìn từ ngoài. Bài này trả lời hai câu hỏi bên trong: làm sao một báo cáo dài vẫn thấy số liệu nhất quán khi người khác đang ghi, và làm sao dữ liệu đã `COMMIT` sống sót khi mất điện?

## Nhiều phiên bản thay cho ghi đè

Cách đơn giản để bảo vệ người đọc là khóa: ai đang đọc thì người ghi phải chờ. Một báo cáo chạy 10 phút sẽ chặn cả cửa hàng.

**MVCC** (multi-version concurrency control) làm khác: sửa một hàng nghĩa là **thêm phiên bản mới**, phiên bản cũ vẫn nằm đó. Mỗi phiên bản ghi lại giao dịch nào tạo ra nó và giao dịch nào thay thế nó.

## Ảnh chụp quyết định bạn thấy gì

Khi bắt đầu, giao dịch nhận một **ảnh chụp** (snapshot): danh sách các giao dịch đã commit tính tới lúc đó. Nó thấy một phiên bản khi người tạo nằm trong ảnh chụp và người thay thế thì không. Không cần khóa để đọc.

## Ghi nhật ký trước

**WAL** (write-ahead log) là một quy tắc: ghi thay đổi vào nhật ký và đẩy nhật ký xuống đĩa **trước** khi báo commit thành công. Trang dữ liệu có thể ghi sau.

Vì sao nhanh hơn? Một giao dịch có thể sửa 10 trang rải rác. Ghi 10 nơi thì chậm, còn nhật ký chỉ nối thêm vào cuối một file.

**Checkpoint** là lúc chép các thay đổi từ bộ nhớ xuống trang dữ liệu. Sau đó phần nhật ký cũ không còn cần cho việc phục hồi.

# Ví dụ

`mvcc.py` và `wal.py` là hai mô hình nhỏ bằng Python. Sản phẩm thật phức tạp hơn nhiều, nhưng ý chính giống nhau.

## Ví dụ mẫu (I Do): báo cáo chạy trong lúc bán hàng

Quy tắc nhìn thấy chỉ vài dòng:

```python
    def read(self, key):
        for version in reversed(self.store.rows.get(key, [])):
            deleted = version.deleted_by is not None and self._sees(version.deleted_by)
            if self._sees(version.created_by) and not deleted:
                return version.value
        return None
```

`_sees(number)` đúng khi đó là chính giao dịch này, hoặc là giao dịch đã commit lúc chụp ảnh. Giờ cho báo cáo và một lần bán chạy xen kẽ (`demo_mvcc.py`):

@@code demo_mvcc.py

@@out demo_mvcc.py

1. Báo cáo là giao dịch 2, ảnh chụp chỉ có giao dịch 1. Nó đọc 10.
2. Lần bán là giao dịch 3. Nó thấy số 9 của chính mình, còn báo cáo vẫn thấy 10.
3. Lần bán commit. Báo cáo **vẫn** đọc 10, vì ảnh chụp đã cố định từ đầu. Đây là mức cô lập kiểu snapshot ở bài 027.
4. Giao dịch mới thấy 9.
5. Hai dòng cuối là hai phiên bản cùng tồn tại. Bản có giá trị 10 bị thay bởi giao dịch 3.

Ở mức `READ COMMITTED`, ảnh chụp được chụp lại cho từng câu lệnh, nên báo cáo sẽ thấy 9 ở lần đọc sau.

## Phục hồi sau khi sập

`demo_wal.py` chuyển tiền hai lần, lần thứ hai sập trước khi ghi `commit`:

@@code demo_wal.py

@@out demo_wal.py

- Đĩa vẫn là số cũ (100 và 50), vì chưa có checkpoint sau hai lần chuyển.
- Nhật ký có đủ lần chuyển đầu, kết thúc bằng `commit`. Phục hồi áp dụng lần này.
- Lần thứ hai có hai bản ghi `set` nhưng không có `commit`, nên bị bỏ. Tổng tiền vẫn là 150.

`COMMIT` thành công nghĩa là bản ghi `commit` đã nằm trên đĩa.

## Cả hai ý trong một file SQLite

SQLite có chế độ WAL. `sqlite_wal.py` mở hai kết nối tới cùng một file:

@@code sqlite_wal.py

@@out sqlite_wal.py

Người đọc và người ghi không chặn nhau, giống mô hình ở trên. SQLite giữ các phiên bản trang mới ngay trong file `-wal`. File `-shm` là bảng tra để tìm trang trong đó. SQLite vẫn chỉ cho một người ghi tại một thời điểm.

## Cùng làm (We Do): ai thấy gì?

Hàng `price` có ba phiên bản:

| Giá trị | Tạo bởi | Thay bởi |
|---|---|---|
| 100 | 1 | 4 |
| 120 | 4 | 6 |
| 150 | 6 | |

Điền giá trị mỗi giao dịch đọc được:

```
Giao dịch 5, ảnh chụp {1, 4}:       ____
Giao dịch 7, ảnh chụp {1, 4, 5}:    ____   (6 chưa commit lúc chụp)
Giao dịch 8, ảnh chụp {1, 4, 5, 6}: ____
Giao dịch 6, ảnh chụp {1, 4}:       ____
```

Gợi ý: với mỗi dòng, hỏi hai câu. Người tạo có trong ảnh chụp không? Người thay có trong ảnh chụp không?

Đáp án: 120, 120, 150, 150. Giao dịch 6 thấy 150 vì đó là thay đổi của chính nó.

## Tự làm (You Do)

1. Trên giấy: sau khi cả bốn giao dịch ở phần Cùng làm kết thúc, những phiên bản nào xóa được?
2. Viết `sell_with_retry`: khi gặp `WriteConflict` thì bắt đầu lại với ảnh chụp mới.
3. Viết `replay(disk, log)`: trả về trạng thái sau khi phục hồi.

Lời giải bài 2 và 3 (`you_do.py`):

@@code you_do.py

@@out you_do.py

Bài 1: xóa được 100 và 120, chỉ giữ 150. Bài 2 chen một lần bán khác vào giữa lúc đọc và ghi; nhờ thử lại nên tồn kho là 8, không phải 9.

# Lỗi hay gặp

## 1. Quên một giao dịch đang mở

`misconception_long_reader.py` mở một giao dịch rồi bỏ quên, trong khi hàng được sửa 1000 lần:

@@code misconception_long_reader.py

@@out misconception_long_reader.py

Vì sao: cơ sở dữ liệu không biết giao dịch cũ sẽ đọc gì tiếp, nên không dám dọn. Trên PostgreSQL, kết nối ở trạng thái `idle in transaction` làm bảng phình to đúng theo cách này. InnoDB cũng phải giữ undo log dài ra.

Sửa: giữ giao dịch ngắn, không gọi API ngoài trong giao dịch, đặt giới hạn thời gian như `idle_in_transaction_session_timeout` của PostgreSQL.

## 2. "Có MVCC rồi thì hai người ghi không đụng nhau"

`misconception_conflict.py` cho hai giao dịch cùng trừ kho:

@@code misconception_conflict.py

@@out misconception_conflict.py

Vì sao: MVCC giúp người đọc và người ghi không chờ nhau. Hai người ghi cùng một hàng vẫn xung đột. Mô hình này báo lỗi ngay; PostgreSQL ở mức `REPEATABLE READ` bắt người sau chờ rồi mới báo lỗi.

Sửa: bắt lỗi và chạy lại cả giao dịch, hoặc dùng một câu `UPDATE ... SET amount = amount - 1`.

## 3. "Dữ liệu ghi thẳng vào bảng thì an toàn hơn ghi nhật ký"

Ghi thẳng vào trang mà mất điện giữa chừng thì trang có thể nửa cũ nửa mới, và không có gì để biết phải sửa thế nào. Nhật ký cho biết chính xác việc nào đã xong.

## 4. Tắt việc đẩy nhật ký xuống đĩa để chạy nhanh

Các cài đặt như `fsync = off` của PostgreSQL làm lệnh `COMMIT` trả về trước khi dữ liệu thật sự nằm trên đĩa. Tài liệu PostgreSQL cảnh báo mất điện có thể làm hỏng dữ liệu không cứu được. Chỉ dùng cho dữ liệu dựng lại được, như cơ sở dữ liệu test.

# Tóm tắt

- MVCC: sửa là thêm phiên bản; ảnh chụp quyết định giao dịch thấy phiên bản nào.
- Người đọc không chặn người ghi; hai người ghi cùng hàng vẫn xung đột.
- Phiên bản cũ phải được dọn, và giao dịch mở lâu cản việc dọn.
- WAL: nhật ký xuống đĩa trước, trang dữ liệu ghi sau.
- Phục hồi áp dụng những giao dịch có bản ghi `commit`, bỏ phần còn lại.

Bài tiếp theo: `035-sql-vs-nosql`, cùng một bài toán với ba cách tổ chức dữ liệu.
=====QUIZ
# Quiz: MVCC và WAL

Trả lời mà không mở lại bài.

1. Trong MVCC, câu `UPDATE` làm gì với giá trị cũ?
2. Một phiên bản có "tạo bởi 4, thay bởi 9". Giao dịch có ảnh chụp `{1, 4, 7}` có thấy nó không? Vì sao?
3. Báo cáo bắt đầu lúc 9:00, một đơn hàng commit lúc 9:01. Ở mức snapshot, báo cáo đọc lúc 9:02 có thấy đơn đó không?
4. Vì sao một giao dịch bỏ quên làm bảng phình to, dù nó chỉ đọc?
5. "Nhờ MVCC, hai người cùng trừ kho một mặt hàng không bao giờ xung đột." Sai ở đâu?
6. WAL yêu cầu điều gì phải xảy ra trước khi báo commit thành công?
7. Đĩa có `{a: 5, b: 5}`. Nhật ký: `set a 3`, `set b 7`, `commit`, `set a 0`, rồi sập. Trạng thái sau phục hồi là gì?
8. Vì sao ghi vào nhật ký nhanh hơn ghi thẳng vào các trang dữ liệu, dù cuối cùng phải ghi cả hai?
9. Checkpoint dùng để làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Giữ lại phiên bản cũ, đánh dấu ai thay thế nó, và thêm phiên bản mới.
2. Có. Người tạo (4) nằm trong ảnh chụp, người thay (9) thì không.
3. Không. Ảnh chụp cố định từ 9:00. Ở `READ COMMITTED` thì có, vì mỗi câu lệnh chụp lại.
4. Cơ sở dữ liệu phải giữ các phiên bản cũ mà ảnh chụp đó có thể cần, nên không dọn được.
5. MVCC tách người đọc khỏi người ghi. Hai người ghi cùng hàng vẫn xung đột: chờ nhau hoặc một bên phải chạy lại.
6. Các bản ghi của giao dịch, gồm bản ghi `commit`, đã nằm trên đĩa trong nhật ký. Sai thường gặp: "trang dữ liệu đã ghi xong".
7. `{a: 3, b: 7}`. `set a 0` không có `commit` nên bị bỏ.
8. Nhật ký chỉ nối vào cuối một file. Các trang dữ liệu nằm rải rác, và có thể gom nhiều thay đổi rồi ghi một lần sau đó.
9. Đưa thay đổi xuống trang dữ liệu, nhờ đó nhật ký cũ không còn cần cho phục hồi và lần phục hồi sau ngắn hơn.

</details>
