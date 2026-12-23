title: Logging: để chương trình kể lại nó đã làm gì
+ https://docs.python.org/3/library/logging.handlers.html
+ https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html  # dữ liệu không được ghi vào log

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng mức log cho một sự kiện.
2. Cấu hình log ở **một chỗ** và lấy logger theo tên module ở mọi chỗ khác.
3. Ghi lỗi kèm traceback bằng `logger.exception`.
4. Gửi log tới nhiều nơi với mức khác nhau, và giữ dữ liệu nhạy cảm ở ngoài log.

# Giải thích

`print` giúp gỡ lỗi khi bạn ngồi trước máy. Khi chương trình chạy trên server lúc 3 giờ sáng, bạn cần biết **lúc nào**, **ở đâu**, **nghiêm trọng ra sao**, và cần tắt bớt chi tiết mà không sửa code.
Module `logging` làm việc đó.

## Năm mức

| Mức | Dùng khi |
|---|---|
| `DEBUG` | chi tiết để dò lỗi, thường tắt khi chạy thật |
| `INFO` | việc bình thường đã xảy ra: đơn đã đặt, đã nhập 200 dòng |
| `WARNING` | bất thường nhưng vẫn chạy tiếp: bỏ qua một dòng hỏng, sắp hết đĩa |
| `ERROR` | một việc thất bại |
| `CRITICAL` | cả chương trình không chạy tiếp được |

Đặt mức `INFO` thì mọi thứ thấp hơn (`DEBUG`) bị bỏ qua.

## Ba nhân vật

```text
logger.info(...) ──> Logger ──> Handler ──> màn hình, file, ...
                     (tên, mức)  (mức, Formatter)
```

- **Logger**: nơi code gọi. Tên dạng `shop.orders` tạo thành cây; bản ghi được chuyển dần lên logger gốc.
- **Handler**: gửi bản ghi đi đâu.
- **Formatter**: bản ghi trông thế nào.

Quy tắc quan trọng nhất: **module chỉ lấy logger và ghi; chỉ chương trình chính mới cấu hình.** Một thư viện tự gọi `basicConfig` sẽ áp đặt lựa chọn của nó lên mọi người dùng.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cấu hình đơn giản

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- Không thấy dòng `checking order` vì nó ở mức `DEBUG`. Đổi một chữ trong `basicConfig` là hiện ra.
- Trong module thật, viết `logging.getLogger(__name__)` để tên logger trùng tên module.
- Giá trị truyền **riêng** (`"id=%s", order_id`), không ghép bằng f-string. `logging` chỉ dựng chuỗi khi bản ghi thật sự được ghi.
- Ví dụ này gửi log ra `stdout` cho dễ xem. Mặc định là `stderr`.

### Ghi lỗi kèm traceback

@@code exception_log.py

Kết quả của `exception_log.py`:

@@out exception_log.py

`logger.exception` chỉ dùng trong `except`; nó ghi ở mức `ERROR` và thêm traceback. Thông điệp nói cả **hậu quả** (`using 0`), điều mà traceback không cho biết.

### Hai nơi nhận, hai mức

`app_logging.py` cho mọi thứ vào file, nhưng chỉ đưa cảnh báo trở lên ra màn hình:

@@code app_logging.py

Dùng trong `handlers.py`:

@@code handlers.py

@@out handlers.py

`RotatingFileHandler` tự đổi file khi đầy và chỉ giữ 3 file cũ, nên log không ăn hết đĩa.

## Cùng làm (We Do): nhập dữ liệu

Thay các `print` bằng mức phù hợp:

```python
except ValueError:
    logger.____("skipped row=%d value=%r", ____, ____)
    continue
...
logger.____("import finished imported=%d skipped=%d", imported, len(rows) - imported)
```

Gợi ý: một dòng hỏng có làm việc nhập thất bại không? Người trực có cần thấy dòng tổng kết không?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

Viết dạng `khóa=giá_trị` giúp tìm và lọc log bằng máy dễ hơn câu văn.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_logging.py`.

1. `RedactFilter`: thay giá trị sau `password=` và `token=` bằng `***`.
2. `JsonFormatter`: mỗi bản ghi thành một dòng JSON.
3. `charge(gateway, order_id, logger)`: ghi đúng **một** bản ghi cho mỗi kết quả, kèm traceback khi lỗi.

@@code you_do.py

`assertLogs` của `unittest` bắt log để test được. Bộ lọc ở bài 1 chỉ là lưới an toàn cuối; cách đúng là đừng đưa mật khẩu vào lời gọi log ngay từ đầu.

## Không ghi gì vào log?

Mật khẩu, token, khóa API, số thẻ, và dữ liệu cá nhân không cần thiết. File log thường được chép đi nhiều nơi và nhiều người đọc được. Ghi `user_id`, đừng ghi email.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Chưa cấu hình mà đã ghi.** Mức mặc định là `WARNING`, nên `info` biến mất không dấu vết.
2. **Gọi `basicConfig` hai lần.** Lần sau không có tác dụng. Hay gặp khi một thư viện đã gọi trước bạn.
3. **Mỗi dòng in hai lần.** Handler gắn vào cả logger con lẫn logger gốc. Chỉ gắn handler vào gốc.
4. **Dùng f-string.** `building text` được in ở dòng cuối dù bản ghi `DEBUG` bị bỏ qua: chuỗi đã được dựng trước khi gọi. Dòng dùng `%s` thì không.
5. **Ghi rồi ném tiếp ở mọi tầng.** Một lỗi hiện năm lần với năm traceback. Ghi ở nơi **xử lý** lỗi, các tầng khác chỉ `raise`.

# Tóm tắt

- Mức cho biết độ nghiêm trọng; cấu hình quyết định hiện từ mức nào.
- Module: `logger = logging.getLogger(__name__)`. Chương trình chính: cấu hình một lần.
- `logger.exception` trong `except` để có traceback.
- Truyền giá trị bằng `%s`, không dùng f-string.
- Không ghi bí mật và dữ liệu cá nhân.

Bài tiếp theo: `043-sqlite3-from-python`, lưu dữ liệu vào cơ sở dữ liệu từ Python.
=====QUIZ
# Quiz: Logging

Trả lời mà không mở lại bài.

1. Chọn mức: (a) đã gửi 200 email; (b) không gửi được email cho một người, sẽ thử lại; (c) giá trị biến trong vòng lặp; (d) không kết nối được cơ sở dữ liệu khi khởi động nên phải thoát.
2. Logger, handler và formatter mỗi thứ lo việc gì?
3. Vì sao module thư viện không nên gọi `basicConfig`?
4. `logger.info("start")` không in gì. Nêu nguyên nhân có khả năng nhất.
5. `logger.error(str(error))` và `logger.exception("...")` khác nhau thế nào khi đang trong `except`?
6. Vì sao `logger.debug("data %s", data)` tốt hơn `logger.debug(f"data {data}")`?
7. Mỗi dòng log xuất hiện hai lần. Kiểm tra điều gì?
8. Dòng sau có vấn đề gì? `logger.info("login %s %s", email, password)`

<details><summary>Đáp án gợi ý</summary>

1. (a) INFO; (b) WARNING; (c) DEBUG; (d) CRITICAL.
2. Logger nhận bản ghi từ code; handler gửi đi đâu; formatter quyết định dạng chữ.
3. Nó áp đặt cấu hình lên ứng dụng, và làm lần gọi của ứng dụng mất tác dụng.
4. Chưa cấu hình, mức mặc định là WARNING.
5. `exception` kèm traceback; `error(str(error))` chỉ còn thông điệp, mất chỗ xảy ra lỗi.
6. Không dựng chuỗi khi mức DEBUG đang tắt.
7. Handler có bị gắn vào cả logger con lẫn logger gốc, hoặc gắn hai lần không.
8. Ghi mật khẩu và email vào log. Ghi `user_id` là đủ.

</details>
