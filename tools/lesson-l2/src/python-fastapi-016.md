title: Test API với TestClient
+ https://fastapi.tiangolo.com/advanced/testing-dependencies/
+ https://starlette.dev/testclient/

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi request có JSON, cookie, file tới API trong test mà không cần chạy máy chủ.
2. Kiểm tra cả mã trạng thái, thân phản hồi, header và tác dụng phụ.
3. Thay dịch vụ ngoài bằng bản giả có ghi chép.
4. Viết test bảo vệ: người lạ bị chặn, lỗi nội bộ không lộ ra ngoài.

# Giải thích

Các bài trước đã dùng `TestClient` trong vài test nhỏ. Bài này dùng nó có hệ thống.

`TestClient(app)` gọi thẳng ứng dụng trong cùng tiến trình: không mở cổng, không qua mạng, nhưng vẫn đi qua **toàn bộ** đường đi thật: định tuyến, dependency, kiểm tra dữ liệu, đổi sang JSON. Vì vậy một test qua HTTP bắt được nhiều lỗi hơn nhiều test gọi thẳng hàm.

## Kiểm tra gì cho mỗi endpoint?

1. **Đúng**: mã trạng thái và thân phản hồi.
2. **Sai dữ liệu**: 422 hoặc mã phù hợp, và dữ liệu không đổi.
3. **Không được phép**: 401 khi chưa đăng nhập, 403 khi thiếu quyền.
4. **Không tồn tại**: 404.
5. **Tác dụng phụ**: đã lưu chưa, gửi email mấy lần.

Phần lớn sự cố thật nằm ở mục 2 tới 5, còn phần lớn test người ta viết là mục 1.

Phiên bản: các bản Starlette mới cảnh báo nên cài `httpx2` thay cho `httpx` khi dùng `TestClient`. Tài liệu FastAPI hiện vẫn hướng dẫn `httpx`, và nó vẫn chạy (kiểm tra ngày 2026-12-22).

# Ví dụ

## Ví dụ mẫu (I Do)

`app.py` có đăng nhập bằng cookie, tải file lên, gửi email và một bug cố ý:

@@code app.py

`conftest.py`:

@@code conftest.py

- `MailBox` là bản giả **có ghi chép**: test hỏi lại nó đã gửi gì.
- `lan` là `client` đã đăng nhập. `TestClient` giữ cookie giữa các request như trình duyệt.

`test_app.py`:

@@code test_app.py

@@out demo.sh

Vài test đáng nói thêm:

- **Giới hạn file** thử đúng ba điểm: 0, vừa đủ, thừa một byte.
- **`raise_server_exceptions`**: mặc định `TestClient` ném lại lỗi của máy chủ, để bug nổ ngay trong test. Muốn kiểm tra khách **nhìn thấy** gì thì tắt nó.
- **`test_public_routes_are_known`**: ai thêm đường dẫn mới sẽ phải sửa danh sách này, và buộc phải nghĩ xem nó có cần đăng nhập không.

## Cùng làm (We Do): đăng xuất

```python
def test_logout(lan):
    assert lan.post("/logout").status_code == 204
    assert lan.get("/me").status_code == ____


def test_strangers_can_log_out_too(____):
    assert client.post("/logout").status_code == ____
```

Gợi ý: đăng xuất hai lần có phải là lỗi không? Thao tác này nên lặp lại được mà không sao.

Đáp án: `401`, `client`, `204`. Viết test trước, rồi thêm endpoint `/logout` dùng `response.delete_cookie("session")`.

## Tự làm (You Do)

1. Viết endpoint `/logout` cho qua hai test trên.
2. Bộ gửi email ném `ConnectionError`. API nên trả lời gì? Viết test rồi sửa code.
3. Dùng `client.get("/openapi.json")` để kiểm tra mọi endpoint `POST` đều khai báo phản hồi 422.
4. Xóa dòng kiểm tra `MAX_BYTES` trong `app.py`. Test nào hỏng?

Gợi ý bài 2: 502 hoặc 503 nếu email là việc chính; vẫn 202 nếu nó được đưa vào hàng đợi.

# Lỗi hay gặp

1. **Chỉ kiểm tra `status_code == 200`.** Endpoint trả về `[]` thay vì ba phần tử vẫn đạt.
2. **Quên dọn `dependency_overrides`.** Test sau nhận bản giả của test trước, và thứ tự chạy quyết định kết quả.
3. **Dùng một `TestClient` toàn cục có đăng nhập.** Cookie của test này lọt sang test kia, nên test "chưa đăng nhập" đạt sai.
4. **Viết `async def test_...` với `TestClient`.** Test bị bỏ qua hoặc báo lỗi. `TestClient` là đồng bộ: dùng `def`.
5. **Quên `with TestClient(app)`** khi ứng dụng có `lifespan` (bài 011).
6. **Mock cả tầng dịch vụ.** Test chỉ còn kiểm tra rằng mock trả về thứ bạn bảo nó trả. Chỉ thay những gì ở ngoài hệ thống của bạn.

# Tóm tắt

- `TestClient` đi qua toàn bộ ứng dụng mà không cần mạng.
- Mỗi endpoint: đúng, sai dữ liệu, không được phép, không tồn tại, tác dụng phụ.
- Fixture cho client, người dùng đã đăng nhập, dịch vụ giả.
- Tắt `raise_server_exceptions` khi muốn xem khách nhận được gì.

Bài tiếp theo: `017-project-bookmarks-api`, ghép cấu hình, cơ sở dữ liệu và test vào một dự án.
=====QUIZ
# Quiz: Test API

Trả lời mà không mở lại bài.

1. `TestClient` có mở cổng mạng không? Nó đi qua những phần nào của ứng dụng?
2. Kể năm loại trường hợp cần test cho `DELETE /orders/{id}`.
3. Viết test tải lên một file 3 byte tên `a.txt`.
4. Làm sao kiểm tra email được gửi đúng một lần mà không gửi thật?
5. `raise_server_exceptions=False` dùng khi nào?
6. Test "chưa đăng nhập thì 401" lại nhận 200 khi chạy cả bộ. Nghi ngờ gì?
7. Test chỉ có `assert response.status_code == 201` sau khi tạo đơn. Bổ sung hai kiểm tra.
8. Vì sao liệt kê hết đường dẫn trong một test lại có ích cho bảo mật?

<details><summary>Đáp án gợi ý</summary>

1. Không. Định tuyến, middleware, dependency, kiểm tra dữ liệu, endpoint, đổi sang JSON.
2. Xóa được; không tồn tại; chưa đăng nhập; đơn của người khác; xóa xong thì đọc lại không còn.
3. `client.post("/files", files={"file": ("a.txt", b"abc")})`.
4. Override dependency bằng đối tượng ghi lại các lần gọi, rồi so danh sách.
5. Khi muốn kiểm tra phản hồi 500 mà khách nhận được.
6. Cookie hoặc `dependency_overrides` còn sót từ test trước.
7. Thân phản hồi đúng dữ liệu; `GET` lại thấy đơn vừa tạo.
8. Ai thêm đường dẫn mới cũng phải sửa test, nên không thể quên hỏi "có cần đăng nhập không?".

</details>
