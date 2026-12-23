title: FastAPI với database: mỗi request một session
+ https://fastapi.tiangolo.com/advanced/events/
+ https://docs.sqlalchemy.org/en/21/orm/session_basics.html

# Mục tiêu

Sau bài này, người học làm được:

1. Tạo engine khi ứng dụng khởi động, và đóng khi tắt.
2. Cấp cho mỗi request một session bằng dependency có `yield`.
3. Đổi lỗi của cơ sở dữ liệu thành mã HTTP đúng.
4. Test API trên một cơ sở dữ liệu tạm.

# Giải thích

Bài 009 có dependency, bài 010 có session. Ghép lại cần trả lời: **cái gì sống bao lâu?**

| Thứ | Sống | Tạo ở đâu |
|---|---|---|
| Engine | suốt đời ứng dụng | `lifespan` |
| Session | một request | dependency `get_session` |
| Đối tượng ORM | trong session | trong endpoint |
| Model Pydantic | ra tới client | FastAPI tạo từ đối tượng ORM |

`lifespan` là một context manager: phần trước `yield` chạy khi ứng dụng khởi động, phần sau chạy khi tắt.

## Nhà máy tạo ứng dụng

`create_app(database_url)` thay cho biến `app` toàn cục. Test gọi nó với một file tạm; máy chủ gọi nó với địa chỉ thật. Hai nơi không bao giờ đụng dữ liệu của nhau.

# Ví dụ

## Ví dụ mẫu (I Do): API sản phẩm

`database.py`:

@@code database.py

`app.py`:

@@code app.py

Lý do của từng quyết định:

- **Endpoint tự `commit`**, còn `get_session` chỉ mở và đóng. Đọc endpoint là biết dữ liệu được chốt ở dòng nào.
- **Bắt `IntegrityError` khi trùng tên** thay vì hỏi trước "đã có chưa?". Hỏi trước rồi mới thêm thì hai request cùng lúc vẫn lọt.
- `from_attributes=True` cho phép `ProductOut` đọc từ đối tượng ORM.
- `sell` kiểm tra và trừ kho trong **một** câu `UPDATE` (`database/core#025`).
- Các endpoint là `def` thường, vì SQLAlchemy ở đây chặn luồng. FastAPI chạy chúng trong nhóm luồng riêng; bài 014 giải thích.

`demo.py`:

@@code demo.py

@@out demo.py

Dữ liệu còn nguyên sau khi khởi động lại, vì nó nằm trong file.

## Cùng làm (We Do): đổi tên sản phẩm

```python
@app.patch("/products/{product_id}", response_model=ProductOut)
def rename(product_id: int, data: RenameIn, session: SessionDep) -> Product:
    product = get_product(product_id, session)
    product.name = ____
    try:
        ____
    except IntegrityError as error:
        raise HTTPException(____, "tên đã được dùng") from error
    return product
```

Gợi ý: có cần `session.add(product)` không? Ai đang theo dõi `product`?

Đáp án: `data.name`, `session.commit()`, `409`. Không cần `add`: đối tượng lấy từ session đã được theo dõi.

## Tự làm (You Do)

1. Thêm `DELETE /products/{id}` trả về 204, và 404 nếu không có.
2. Thêm lọc `GET /products?q=trà` bằng `contains(..., autoescape=True)`.
3. Viết test: 12 người mua cùng lúc khi chỉ còn 5 món. Sau đó đổi `sell` thành "đọc rồi trừ" và xem test nói gì.

Lời giải bài 3 nằm trong `test_app.py`:

@@code test_app.py

`TestClient` phải dùng trong `with`, nếu không `lifespan` không chạy và `app.state.engine` không tồn tại.

# Lỗi hay gặp

1. **Trả đối tượng ORM ra ngoài mà không có `response_model`.** Mọi cột đều lộ, gồm cả cột bạn thêm sau này.
2. **Tạo engine trong từng request.** Mỗi lần mở kết nối lại từ đầu, và số kết nối tăng tới khi cơ sở dữ liệu từ chối.
3. **`create_all` trên máy chủ thật.** Nó chỉ tạo bảng còn thiếu, không sửa bảng đã có. Dùng migration (bài 012).
4. **Trả 500 cho lỗi trùng tên.** Người gọi không biết phải làm gì. Trùng là 409, không tìm thấy là 404, sai dạng là 422.
5. **Đọc rồi mới ghi khi có tranh chấp.** Xem bài tập 3.
6. **Test dùng chung `shop.db` với lúc phát triển.** Test xóa mất dữ liệu của bạn, hoặc hỏng vì dữ liệu cũ.

# Tóm tắt

- Engine theo ứng dụng, session theo request.
- `create_app(url)` giúp test có cơ sở dữ liệu riêng.
- Endpoint quyết định lúc `commit`; lỗi ràng buộc thành 409.
- `response_model` là hàng rào giữa bảng và client.

Bài tiếp theo: `012-alembic-migrations`, đổi bảng khi đã có dữ liệu.
=====QUIZ
# Quiz: FastAPI với database

Trả lời mà không mở lại bài.

1. Engine và session được tạo ở đâu, và khi nào bị đóng?
2. Vì sao dùng `create_app(url)` thay vì một biến `app` toàn cục có địa chỉ cố định?
3. "Kiểm tra tên đã có chưa bằng `SELECT`, chưa có thì `INSERT`". Nêu tình huống làm nó hỏng.
4. Chọn mã: trùng tên; không có sản phẩm; `stock` là chữ; hết hàng.
5. `from_attributes=True` để làm gì?
6. Test báo `'State' object has no attribute 'engine'`. Bạn quên gì?
7. Lấy `product` từ session, đổi `product.name`. Có cần `session.add` không?
8. Vì sao `create_all` không đủ khi bảng cần thêm cột?

<details><summary>Đáp án gợi ý</summary>

1. Engine trong `lifespan`, đóng khi ứng dụng tắt. Session trong dependency, đóng sau mỗi request.
2. Test và máy thật dùng cơ sở dữ liệu khác nhau mà không sửa code.
3. Hai request cùng `SELECT` trước khi ai kịp `INSERT`.
4. 409; 404; 422; 409.
5. Cho Pydantic đọc thuộc tính của đối tượng ORM thay vì chỉ nhận `dict`.
6. Dùng `TestClient` trong `with` để `lifespan` chạy.
7. Không, nó đang được session theo dõi.
8. Nó chỉ tạo bảng còn thiếu, không sửa bảng đã có.

</details>
