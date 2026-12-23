title: Dependency injection: endpoint chỉ xin, không tự tạo
+ https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/
+ https://fastapi.tiangolo.com/advanced/testing-dependencies/

# Mục tiêu

Sau bài này, người học làm được:

1. Tách phần lặp lại (phân trang, đăng nhập, kết nối) thành dependency.
2. Viết dependency có `yield` để mở rồi luôn đóng tài nguyên.
3. Ghép dependency này dựa trên dependency khác.
4. Thay dependency thật bằng bản giả khi test.

# Giải thích

Bài 003 khai báo `limit` và `offset` trong một endpoint. Có mười endpoint dạng danh sách thì chép mười lần. Đọc token cũng vậy, mở kết nối cũng vậy.

**Dependency** là một hàm bình thường. Endpoint ghi trong tham số: "tôi cần kết quả của hàm này", bằng `Annotated[Kiểu, Depends(hàm)]`. FastAPI gọi hàm đó trước, rồi đưa kết quả vào. Điều đáng giá: hàm dependency cũng khai báo được query, header, và xin dependency khác, y như một endpoint.

Bạn đã gặp ý này ở fixture của pytest (`python/core#041`): ghi tên thứ mình cần, không tự tạo.

## Ba lợi ích

- Quy tắc viết một chỗ.
- Endpoint chỉ còn việc chính của nó.
- Khi test, thay được phần khó (cơ sở dữ liệu, dịch vụ ngoài) mà không sửa code.

# Ví dụ

## Ví dụ mẫu (I Do): API ghi chú

`app.py`:

@@code app.py

- `get_page` có luôn kiểm tra khoảng giá trị; mọi endpoint dùng `PageDep` đều được bảo vệ như nhau.
- `get_store` có `yield`: phần trước chạy trước endpoint, phần trong `finally` chạy sau, kể cả khi có lỗi.
- `require_admin` xin `get_user`, tạo thành chuỗi: đọc token, tìm người dùng, kiểm tra quyền.
- `PageDep = Annotated[...]` là tên gọi tắt, để chữ ký endpoint ngắn gọn.
- `delete_all` không cần giá trị trả về của dependency, chỉ cần nó **chặn** người không có quyền, nên khai báo trong `dependencies=[...]`.

`demo.py`:

@@code demo.py

@@out demo.py

Lan bị từ chối khi xóa: 403 nghĩa là "biết bạn là ai, nhưng không cho phép", khác với 401 "chưa biết bạn là ai".

### Gọi mấy lần?

`cache.py` có hai nơi cùng cần `get_settings`:

@@out cache.py

Trong **một** request, mỗi dependency chỉ chạy một lần và được dùng chung. Request sau thì chạy lại.

## Cùng làm (We Do): đo thời gian xử lý

```python
def get_timer() -> Iterator[None]:
    start = time.perf_counter()
    ____
    ____:
        logger.info("took %.3fs", time.perf_counter() - start)


@app.get("/report", dependencies=[____(get_timer)])
def report(): ...
```

Gợi ý: muốn ghi thời gian cả khi endpoint bị lỗi thì cần cấu trúc nào? Endpoint có dùng giá trị của dependency này không?

Đáp án: `try: yield` với `finally:`, và `Depends`.

## Tự làm (You Do)

1. Viết `get_note(note_id, store)` trả về ghi chú, hoặc ném 404. Dùng nó cho `GET`, `PATCH`, `DELETE /notes/{note_id}`.
2. Viết `require_role(role)` nhận tham số: `Depends(require_role("editor"))`. Gợi ý: một hàm trả về hàm.
3. Viết test cho endpoint xóa mà không cần token thật.

Lời giải bài 3 nằm trong `test_app.py`:

@@code test_app.py

`app.dependency_overrides` ánh xạ hàm gốc sang bản thay. Phải `clear()` sau mỗi test, nếu không bản giả còn dính sang test sau.

# Lỗi hay gặp

1. **Viết `Depends(get_store())`.** Bạn đang gọi hàm lúc khởi động. Đưa chính hàm: `Depends(get_store)`.
2. **`yield` không có `finally`.** Endpoint ném lỗi thì phần đóng không chạy.
3. **Override sai khóa.** `dependency_overrides` cần đúng **đối tượng hàm** mà endpoint đang dùng. Nhập từ đúng module.
4. **Kiểm tra quyền trong thân từng endpoint.** Quên một chỗ là thành lỗ hổng. Đặt dependency cho cả router: `APIRouter(dependencies=[Depends(require_admin)])`.
5. **Dùng `Depends` cho mọi thứ.** Hàm tính thuế thuần túy thì gọi trực tiếp. Dependency dành cho thứ gắn với request hoặc cần thay khi test.

# Tóm tắt

- `Annotated[Kiểu, Depends(hàm)]`: endpoint nói mình cần gì.
- `yield` trong `try/finally` cho tài nguyên phải đóng.
- Dependency xin được dependency khác; mỗi cái chạy một lần mỗi request.
- `dependency_overrides` để thay khi test, và nhớ dọn.

Bài tiếp theo: `010-sqlalchemy-orm`, làm việc với cơ sở dữ liệu qua đối tượng Python.
=====QUIZ
# Quiz: Dependency injection

Trả lời mà không mở lại bài.

1. Dependency khác gì với việc gọi thẳng hàm trong thân endpoint?
2. Viết dependency mở file và luôn đóng nó sau request.
3. Hai dependency cùng cần `get_db` trong một request. Có mấy kết nối?
4. Phân biệt 401 và 403 trong ví dụ này.
5. Endpoint chỉ cần chặn người lạ, không dùng thông tin người dùng. Khai báo thế nào?
6. `Depends(get_user())` sai ở đâu?
7. Test thay `get_user` bằng bản giả nhưng các test sau cũng bị ảnh hưởng. Sửa ra sao?
8. Làm thế nào để cả nhóm route `/admin/...` đều cần quyền quản trị mà không ghi lại ở từng endpoint?

<details><summary>Đáp án gợi ý</summary>

1. FastAPI đọc được tham số của nó (query, header), dọn dẹp giúp, dùng lại trong request, và thay được khi test.
2. `def get_file(): f = open(...)`, rồi `try: yield f` và `finally: f.close()`.
3. Một: kết quả được dùng chung trong request.
4. 401: chưa xác định được người dùng. 403: đã biết nhưng không đủ quyền.
5. `dependencies=[Depends(get_user)]` trong decorator.
6. Gọi hàm ngay lúc khai báo. Bỏ ngoặc.
7. `app.dependency_overrides.clear()` trong phần dọn dẹp của fixture.
8. `APIRouter(prefix="/admin", dependencies=[Depends(require_admin)])`.

</details>
