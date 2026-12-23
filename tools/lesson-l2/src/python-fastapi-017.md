title: Mini-project: API bookmark có cấu hình, database và test
+ https://docs.python.org/3/library/secrets.html#secrets.compare_digest
+ https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một API hoàn chỉnh từ cấu hình, cơ sở dữ liệu, dịch vụ và endpoint.
2. Bảo vệ cả nhóm route bằng một token đọc từ môi trường.
3. Kết hợp code đồng bộ (SQLAlchemy) với bất đồng bộ (gọi mạng) đúng cách.
4. Viết bộ test bắt được lỗi quyền, lỗi N+1 và lỗi mạng.

# Giải thích

Dự án cuối của bậc L2. Yêu cầu: lưu địa chỉ web kèm nhãn, lọc theo nhãn, kiểm tra liên kết nào đã chết. Chỉ chủ nhân có token mới dùng được.

```text
bookmarks/
├─ config.py    Settings từ môi trường (015)
├─ models.py    Bookmark, Tag, bảng nối (010)
├─ schemas.py   dữ liệu vào và ra (008)
├─ service.py   nghiệp vụ, không biết HTTP (013)
└─ api.py       endpoint, dependency, create_app (009, 011, 014)
```

Hai quyết định cần nghĩ trước:

- **Token** được so bằng `secrets.compare_digest`. So bằng `==` dừng ở ký tự sai đầu tiên, nên thời gian trả lời lộ dần token.
- **Kiểm tra liên kết** là gọi mạng, nên dùng `async`. Phần đọc cơ sở dữ liệu là đồng bộ, nên được đẩy sang luồng khác.

# Ví dụ

## Ví dụ mẫu (I Do)

`config.py` và `models.py`:

@@code bookmarks/config.py

@@code bookmarks/models.py

`service.py`:

@@code bookmarks/service.py

`_tags` lấy mọi nhãn đã có bằng **một** câu truy vấn, rồi chỉ tạo những nhãn còn thiếu.

`api.py`:

@@code bookmarks/api.py

- `dependencies=[Depends(require_token)]` đặt ở router: route mới tự động được bảo vệ.
- `get_link_checker` trả về hàm gọi mạng. Test thay nó, nên không test nào chạm vào internet.
- `follow_redirects=False`: không tự động đi theo chuyển hướng tới nơi lạ. Xem mục Lỗi hay gặp.

## Cùng làm (We Do): test chống N+1

Danh sách 10 bookmark, mỗi cái một nhãn. Phải chạy đúng mấy câu SQL?

```python
queries = []
event.listen(app.state.engine, "____", lambda *args: queries.append(args[2]))
assert len(client.get("/bookmarks").json()) == 10
assert len(queries) == ____
```

Gợi ý: một câu cho bookmark. `selectinload` thêm mấy câu?

Đáp án: `before_cursor_execute`, `2`. Bỏ `selectinload` trong `list` thì test này báo 11.

## Tự làm (You Do)

1. Viết các test còn lại trước khi xem lời giải: thiếu token, trùng địa chỉ, nhãn dùng chung giữa hai bookmark, địa chỉ `javascript:`, liên kết chậm.
2. Thêm `DELETE /bookmarks/{id}`. Nhãn không còn ai dùng thì xử lý thế nào?
3. Thay `create_all` bằng Alembic (bài 012), và cho fixture chạy migration.
4. Thêm nhiều người dùng: mỗi người chỉ thấy bookmark của mình. Test nào quan trọng nhất?

`conftest.py`:

@@code conftest.py

`test_bookmarks.py`:

@@code test_bookmarks.py

Bài 4: test rằng Minh đọc hoặc xóa bookmark của Lan thì nhận 404, vì trả 403 là tiết lộ rằng nó tồn tại.

Chạy thật: đặt `BOOKMARKS_API_TOKEN`, rồi viết một file `main.py` có `app = create_app(Settings())` và chạy `uvicorn main:app`.

# Lỗi hay gặp

1. **Máy chủ gọi tới địa chỉ do người dùng nhập (SSRF).** Ai đó lưu `http://169.254.169.254/...` hoặc `http://localhost:8001/admin`, và máy chủ của bạn ngoan ngoãn gọi vào mạng nội bộ. Ở đây chỉ chủ nhân có token nên rủi ro thấp. Với API công khai, phải chặn các dải IP nội bộ sau khi phân giải tên miền; `HttpUrl` không làm việc đó.
2. **Tạo `Tag` mới mà không tìm cái cũ.** Bookmark thứ hai có nhãn `web` sẽ hỏng vì trùng tên. `test_tags_are_shared_between_bookmarks` canh lỗi này.
3. **Bắt mọi `IntegrityError` thành "trùng địa chỉ".** Hai request cùng tạo một nhãn mới cũng gây lỗi này. Bài này chấp nhận; hệ thống bận rộn thì thử lại một lần.
4. **Gọi thẳng `service.list` trong endpoint `async`.** Nó chặn vòng lặp sự kiện (bài 014).
5. **Hiển thị địa chỉ `javascript:` thành liên kết.** Bấm vào là chạy mã. `HttpUrl` chỉ nhận `http` và `https`.

# Tóm tắt

- `create_app(settings)` ghép mọi phần; test đưa cấu hình riêng.
- Bảo vệ ở mức router, so token bằng `compare_digest`.
- Nghiệp vụ ném lỗi riêng, tầng API đổi sang mã HTTP.
- Test đếm số câu truy vấn để chặn N+1.
- Mọi lời gọi ra ngoài đều thay được và có giới hạn thời gian.

Bài tiếp theo: `018-auth-oauth2-jwt` (bậc L3), nhiều người dùng, mật khẩu và JWT.
=====QUIZ
# Quiz: API bookmark

Trả lời mà không mở lại bài.

1. Vì sao đặt `require_token` ở router thay vì ở từng endpoint?
2. So token bằng `==` có vấn đề gì?
3. Endpoint `/check` là `async def` nhưng cần đọc cơ sở dữ liệu bằng SQLAlchemy đồng bộ. Xử lý thế nào?
4. Test nào sẽ báo nếu ai đó bỏ `selectinload`?
5. SSRF là gì? Cho một địa chỉ nguy hiểm.
6. Nhãn `web` đã có, lưu bookmark mới cũng có nhãn `web`. Code phải làm gì để không lỗi?
7. Vì sao test không gọi internet thật? Code làm thế nào để thay được?
8. Token chỉ có 5 ký tự. Chương trình phản ứng lúc nào, và vì sao như vậy là tốt?

<details><summary>Đáp án gợi ý</summary>

1. Route mới tự được bảo vệ, không thể quên.
2. Thời gian so sánh lộ thông tin về số ký tự đầu đúng.
3. `await asyncio.to_thread(service.list, ...)`.
4. Test đếm số câu truy vấn.
5. Máy chủ bị lừa gọi tới mạng nội bộ. `http://169.254.169.254/`, `http://localhost:...`.
6. Tìm nhãn đã có rồi dùng lại, chỉ tạo nhãn còn thiếu.
7. Chậm và không ổn định. Hàm gọi mạng là một dependency nên override được.
8. Lúc khởi động, vì `min_length=16`. Sai cấu hình lộ ra trước khi có khách.

</details>
