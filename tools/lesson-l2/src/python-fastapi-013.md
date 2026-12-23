title: Mini-project: API ghi chú có database và phân trang
+ https://fastapi.tiangolo.com/tutorial/bigger-applications/
+ https://fastapi.tiangolo.com/tutorial/body-updates/

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một API thành các tầng: đường dẫn, dịch vụ, model, schema.
2. Viết `PATCH` chỉ sửa những trường được gửi lên.
3. Phân trang có tổng số, thứ tự cố định và giới hạn trên.
4. Test qua HTTP trên cơ sở dữ liệu được dựng bằng chính migration.

# Giải thích

Dự án ghép bài 008 tới 012. Yêu cầu: tạo, xem, tìm, sửa, xóa ghi chú; ghi chú được ghim nằm trên cùng.

## Bốn file, bốn việc

```text
notes/
├─ api.py       HTTP: đường dẫn, mã trạng thái, dependency
├─ service.py   việc cần làm; không biết gì về HTTP
├─ models.py    bảng (SQLAlchemy)
└─ schemas.py   dữ liệu vào và ra (Pydantic)
```

Quy tắc: `service.py` không nhập gì từ FastAPI. Nó ném `NoteNotFound`; việc đổi thành 404 thuộc về `api.py`. Nhờ vậy dịch vụ dùng lại được trong một script hay một công việc nền.

## Phân trang cần ba thứ

- **Thứ tự cố định**, kết thúc bằng một cột duy nhất (`id`). Thiếu nó, một ghi chú có thể xuất hiện ở hai trang.
- **Giới hạn trên** cho `limit`. Không có thì ai đó gửi `limit=10000000`.
- **Tổng số**, để giao diện biết còn bao nhiêu trang.

# Ví dụ

## Ví dụ mẫu (I Do)

`service.py`:

@@code notes/service.py

`matches` được dựng một lần, rồi dùng cho cả đếm lẫn lấy trang, nên hai con số không thể lệch điều kiện nhau.

`api.py`:

@@code notes/api.py

- `add_exception_handler` đổi `NoteNotFound` thành 404 ở **một** chỗ, cho mọi endpoint.
- Thời gian lấy ở tầng ngoài rồi truyền vào dịch vụ, nên dịch vụ dễ test.

## Cùng làm (We Do): PATCH

Người dùng gửi `{"pinned": true}`. Tiêu đề và nội dung phải giữ nguyên:

```python
@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, data: NoteUpdate, service: ServiceDep) -> Note:
    return service.update(note_id, data.model_dump(____=True))
```

Gợi ý: `NoteUpdate` có giá trị mặc định cho mọi trường. Làm sao phân biệt "không gửi" với "gửi đúng giá trị mặc định"?

Đáp án: `exclude_unset`. Pydantic nhớ trường nào thật sự được gửi. `schemas.py`:

@@code notes/schemas.py

Giá trị mặc định `"unchanged"` không bao giờ được dùng tới; nó chỉ khiến trường thành không bắt buộc mà vẫn từ chối `null`. Viết `Title | None = None` thì client gửi `null` sẽ lọt qua và lỗi ở cơ sở dữ liệu.

## Tự làm (You Do)

1. Viết test cho phân trang: ba trang liên tiếp không trùng, không sót.
2. Tìm `50%` không được trả về mọi ghi chú. Viết test, và xem `autoescape=True` làm gì khi bỏ đi.
3. Thêm nhãn cho ghi chú: bảng `tags`, bảng nối, migration mới, lọc `?tag=`.
4. Đổi phân trang sang dạng con trỏ: `?after_id=120`. Khi nào nó tốt hơn `offset`?

Lời giải bài 1 và 2 cùng các test khác (`test_notes.py`):

@@code test_notes.py

Fixture dựng bảng bằng `alembic upgrade head` rồi `check`, nên mỗi lần chạy test cũng là một lần kiểm tra migration. Bài 4: với `offset` lớn, cơ sở dữ liệu vẫn phải đi qua mọi hàng bị bỏ; và khi có ghi chú mới chen vào, các trang bị xô lệch.

Chạy thử bằng tay: `alembic upgrade head`, rồi `uvicorn --factory notes.api:create_app --reload`, mở http://localhost:8000/docs.

# Lỗi hay gặp

1. **`model_dump()` không có `exclude_unset` trong `PATCH`.** Sửa tiêu đề làm nội dung bị xóa trắng.
2. **Sắp xếp chỉ theo `pinned`.** Các ghi chú bằng nhau được trả về theo thứ tự tùy ý, và phân trang bị trùng.
3. **Ném `HTTPException` trong tầng dịch vụ.** Gọi từ script thì nhận về một lỗi HTTP vô nghĩa.
4. **Đếm bằng `len(session.scalars(...).all())`.** Tải cả bảng về chỉ để biết một con số.
5. **Test dựng bảng bằng `create_all`.** Test xanh trong khi migration thiếu một cột, và máy chủ hỏng.

# Tóm tắt

- HTTP ở ngoài, nghiệp vụ ở trong; lỗi nghiệp vụ được đổi sang mã HTTP tại một chỗ.
- `PATCH` dùng `exclude_unset`.
- Phân trang: thứ tự duy nhất, giới hạn, tổng số.
- Test chạy trên bảng do migration dựng.

Bài tiếp theo: `014-async-endpoints`, khi nào viết `async def`.
=====QUIZ
# Quiz: API ghi chú

Trả lời mà không mở lại bài.

1. Vì sao `service.py` không được nhập `HTTPException`?
2. `exclude_unset` khác `exclude_none` ở điểm nào? Vì sao `PATCH` cần cái đầu?
3. Phân trang sắp theo `created_at` nhưng nhiều hàng có cùng thời điểm. Lỗi gì xảy ra? Sửa thế nào?
4. Client gửi `limit=1000000`. API này trả lời gì?
5. Ghi chú không tồn tại: ba endpoint đều trả 404 cùng một dạng. Code viết ở đâu?
6. Người dùng tìm `%` và nhận về mọi ghi chú. Thiếu gì?
7. Lợi ích của việc test chạy `alembic upgrade head` thay vì `create_all`?
8. Khi nào phân trang bằng con trỏ tốt hơn `offset`?

<details><summary>Đáp án gợi ý</summary>

1. Để dùng được ngoài HTTP, và để một chỗ quyết định mã trạng thái.
2. `exclude_unset` bỏ trường không được gửi; `exclude_none` bỏ trường có giá trị `None`, nên không xóa được giá trị một cách cố ý.
3. Hàng có thể lặp hoặc sót giữa các trang. Thêm `id` vào cuối `order_by`.
4. 422, vì `le=100`.
5. Một exception handler cho `NoteNotFound`.
6. `autoescape=True`.
7. Kiểm tra luôn migration, đúng thứ mà máy chủ sẽ chạy.
8. Dữ liệu lớn, hoặc dữ liệu mới chen vào liên tục.

</details>
