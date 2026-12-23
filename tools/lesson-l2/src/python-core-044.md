title: Mini-project: quản lý kho có test, log và SQLite
+ https://docs.pytest.org/en/stable/how-to/logging.html
+ https://docs.python.org/3/library/sqlite3.html

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một ứng dụng nhỏ từ dataclass, SQLite và logging, có type hint.
2. Bảo đảm số lượng tồn và lịch sử không bao giờ lệch nhau.
3. Thiết kế một nhóm lỗi để nơi gọi bắt được đúng mức mình cần.
4. Viết bộ test có cả ranh giới, lỗi, log và khởi động lại chương trình.

# Giải thích

Dự án ghép các bài 038 tới 043. Yêu cầu từ một cửa hàng:

1. Thêm sản phẩm, nhập kho, xuất kho.
2. Không bao giờ xuất quá số đang có.
3. Mỗi thay đổi để lại một dòng lịch sử.
4. Còn tới mức cảnh báo thì ghi log.

## Quyết định trước khi viết

- **Dataclass `Product`** chỉ là ảnh chụp dữ liệu, bất biến. Số lượng thật nằm trong cơ sở dữ liệu.
- **Lớp `Inventory`** là nơi duy nhất chứa SQL (bài 043) và nhận kết nối từ ngoài.
- **Lỗi** có một lớp cha chung. Màn hình bắt `InventoryError` cho mọi trường hợp đã lường trước, còn nơi cần xử lý riêng thì bắt `NotEnoughStock`.
- **Hai lớp bảo vệ** cho số lượng: điều kiện trong câu `UPDATE`, và `CHECK (quantity >= 0)` trong lược đồ.

# Ví dụ

## Ví dụ mẫu (I Do): `inventory.py`

@@code inventory.py

Lý do của những chỗ đáng chú ý:

- `receive` và `ship` cùng đi qua `_move`. Quy tắc và lịch sử viết một lần.
- `UPDATE ... AND quantity + ? >= 0` vừa kiểm tra vừa sửa trong một lệnh. Đọc trước rồi mới sửa thì hai người cùng lúc có thể cùng lấy món cuối cùng (`database/core#025`).
- `rowcount == 0` có hai nguyên nhân: không có sản phẩm, hoặc không đủ hàng. Gọi `self.get(sku)` sẽ tự ném `UnknownProduct` trong trường hợp đầu.
- `with self._conn` bao cả hai lệnh ghi, nên chúng cùng thành công hoặc cùng bị hủy.
- Ghi log **sau khi** giao dịch đã chốt. Ghi trước thì log có thể kể về một việc đã bị hủy.

Dùng thử (`demo.py`):

@@code demo.py

@@out demo.py

## Cùng làm (We Do): test cảnh báo đúng ranh giới

Mức cảnh báo của trà là 5, đang có 10. Fixture `caplog` của pytest giữ lại các bản ghi log:

```python
def test_low_stock_is_logged_at_the_mark(inventory, tea, caplog):
    inventory.ship("TEA", ____)          # 6 left
    assert caplog.records == ____
    inventory.ship("TEA", ____)          # exactly 5 left
    assert [record.message for record in caplog.records] == [____]
```

Gợi ý: mặc định `caplog` chỉ giữ từ mức `WARNING`. Các bản ghi `INFO` có nằm trong đó không?

Đáp án: `4`, `[]`, `1`, `"low stock sku=TEA quantity=5"`.

## Tự làm (You Do)

1. Viết các test còn lại **trước khi** xem lời giải: xuất hết sạch, xuất quá một món, sản phẩm không tồn tại, số lượng 0 và âm, thêm trùng mã.
2. Chứng minh rằng nếu ghi lịch sử thất bại thì số lượng cũng không đổi. Làm sao để việc ghi lịch sử thất bại trong test?
3. Thêm `stocktake(sku, counted)`: kiểm kê thực tế, ghi lại phần chênh lệch với lý do `"stocktake"`. Không chênh lệch thì không ghi gì.
4. Viết giao diện dòng lệnh nhỏ bằng `argparse`: `python cli.py ship TEA 3`.

`conftest.py`:

@@code conftest.py

`test_inventory.py`:

@@code test_inventory.py

- `caught.value` là chính đối tượng lỗi, nên đọc được thuộc tính `available`.
- Bài 2: xóa bảng `movements` làm lệnh thứ hai hỏng. Test này động vào `_conn` bên trong lớp; đó là ngoại lệ chấp nhận được để dựng một sự cố khó tạo ra bằng cách khác.
- `test_data_survives_a_restart` dùng file thật. Mọi test kia dùng `:memory:`, nên quên `commit` sẽ không lộ ra ở đó.

# Lỗi hay gặp

1. **Chỉ test `pytest.raises` khi từ chối.** Hàm có thể ném lỗi **sau khi** đã trừ kho. Luôn kiểm tra dữ liệu còn nguyên.
2. **Ghi lịch sử ở giao dịch khác.** Mất điện ở giữa là số lượng và lịch sử lệch nhau mãi.
3. **Bắt `sqlite3.IntegrityError` rồi gọi mọi thứ là "trùng mã".** `low_mark` âm cũng gây lỗi này. Kiểm tra `sqlite_errorcode`, và có test cho cả hai.
4. **So nguyên câu log ở mức `INFO` trong mọi test.** Đổi một chữ là hỏng mười test. Chỉ kiểm tra log khi nó **là yêu cầu**, như cảnh báo ở đây.
5. **Lưu `quantity` trong đối tượng Python rồi tự cộng trừ.** Người khác đổi trong cơ sở dữ liệu thì bản trong bộ nhớ đã cũ.

# Tóm tắt

- Dữ liệu bất biến, một lớp giữ SQL, kết nối đưa từ ngoài vào.
- Kiểm tra và thay đổi trong cùng một câu lệnh, cùng một giao dịch với lịch sử.
- Một lớp lỗi cha cho mọi lỗi đã lường trước.
- Test ranh giới, test "không có gì thay đổi", và ít nhất một test với file thật.

Bài tiếp theo: `045-pyproject-toml`, đóng gói dự án để người khác cài được.
=====QUIZ
# Quiz: Kho hàng có test

Trả lời mà không mở lại bài.

1. Vì sao điều kiện "còn đủ hàng" nằm trong câu `UPDATE` chứ không phải trong một câu `SELECT` trước đó?
2. `rowcount == 0` sau `UPDATE` có thể do những nguyên nhân nào? Code phân biệt bằng cách nào?
3. Vì sao ghi log sau khi khối `with self._conn` kết thúc?
4. Lợi ích của lớp cha `InventoryError` là gì?
5. Test nào bắt được lỗi "ném lỗi nhưng kho vẫn bị trừ"?
6. Mọi test dùng `:memory:` đều đạt, nhưng dữ liệu mất khi mở lại chương trình. Thiếu test gì?
7. Mức cảnh báo là 5. Nên test cảnh báo ở những số lượng nào?
8. Vì sao `Product` là `frozen=True`?

<details><summary>Đáp án gợi ý</summary>

1. Giữa hai câu lệnh, người khác có thể lấy mất hàng. Một câu lệnh thì không ai chen vào được.
2. Sản phẩm không tồn tại hoặc không đủ hàng. Gọi `get`, nó ném `UnknownProduct` nếu không có.
3. Giao dịch có thể bị hủy; log không được kể về việc chưa xảy ra.
4. Nơi gọi bắt mọi lỗi đã lường trước bằng một dòng, còn bug thì không bị nuốt.
5. Test kiểm tra số lượng và lịch sử sau khi bị từ chối.
6. Test dùng file thật, đóng rồi mở lại.
7. 6 (chưa cảnh báo) và 5 (có cảnh báo).
8. Nó là ảnh chụp; sửa nó không làm đổi cơ sở dữ liệu nên dễ gây hiểu nhầm.

</details>
