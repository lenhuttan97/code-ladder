title: REST API đầu đến cuối
+ https://spring.io/guides/gs/rest-service/  # hướng dẫn controller trả JSON
+ https://docs.spring.io/spring-boot/reference/features/json.html  # Jackson 3 là mặc định, bean JsonMapper

# Mục tiêu

Sau bài này, người học làm được:

1. Viết controller có GET, POST, DELETE.
2. Đọc tham số đường dẫn, tham số truy vấn và body JSON.
3. Trả đúng mã trạng thái bằng `ResponseEntity`.
4. Phân biệt lỗi do khách và do server.

# Giải thích

Bài 001 trả một chuỗi. API thật trả JSON và nói kết quả bằng **mã trạng thái**.

## 1. Ánh xạ đường dẫn

`@RestController` = controller mà giá trị trả về là body. `@RequestMapping("/books")` đặt tiền tố; `@GetMapping`, `@PostMapping`, `@DeleteMapping` chọn phương thức HTTP.

| Lấy gì | Annotation |
|---|---|
| `/books/{id}` | `@PathVariable long id` |
| `?author=...` | `@RequestParam(required = false) String author` |
| body JSON | `@RequestBody NewBook request` |

## 2. JSON

Boot 4 dùng **Jackson 3** (package `tools.jackson`). Record được đổi thành JSON theo tên thành phần, và ngược lại. Thời gian `LocalDate` thành chuỗi `2026-01-01`.

## 3. `ResponseEntity`

Mã trạng thái là một phần của câu trả lời:

| Tình huống | Mã |
|---|---|
| đọc được | 200 |
| tạo mới | 201 + `Location` |
| xóa xong, không có body | 204 |
| body hỏng hay thiếu tham số | 400 |
| không có | 404 |

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): kho sách

@@code demo/Book.java

@@code demo/NewBook.java

`NewBook` tách khỏi `Book`: khách không được tự đặt `id` và ngày tạo.

@@code demo/BookRepository.java

@@code demo/BookController.java

`Application` chỉ có `@SpringBootApplication`; `main` gọi lần lượt các endpoint bằng `Http.java`, vài dòng `HttpClient` in mã trạng thái (body lỗi mặc định có dấu thời gian nên được ẩn):

@@code demo/Application.java

@@code demo/Main.java

@@out demo.txt

- `ResponseEntity.of(Optional)`: có thì 200, rỗng thì 404.
- POST trả 201 và đường dẫn của thứ vừa tạo.
- JSON hỏng bị Spring từ chối bằng 400 trước khi tới code của bạn.
- Lọc theo `Code Ladder` lúc đầu rỗng vì sách có sẵn của `Khách B`.

## Cùng làm (We Do): tra tồn kho

```java
@GetMapping("/stock/{item}")
ResponseEntity<Integer> get(@____ String item) {
    Integer count = stock.get(item);
    return count == null ? ResponseEntity.____().build() : ResponseEntity.____(count);
}
```

Đáp án: `PathVariable`, `notFound`, `ok`.

@@out weDo.txt

## Tự làm (You Do)

1. `/sum?a=&b=` với `b` mặc định 0; xem chuyện gì khi thiếu `a` hoặc `a` là chữ (`youDo1/`).
2. `PUT /profile` thay cả hồ sơ. Chú ý trường bị thiếu trong body (`youDo2/`).
3. `POST /jobs` trả 202 bằng `@ResponseStatus`; thử GET cùng đường dẫn (`youDo3/`).

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

`PUT` thay **toàn bộ**, nên `email` thiếu thành `null`. Muốn sửa một phần thì dùng `PATCH` và tự quyết trường nào giữ.

# Lỗi hay gặp

**Trả `null` cho "không tìm thấy"** (`misconceptionNull/Main.java`):

@@out misconceptionNull.txt

200 với body rỗng. Khách tưởng là thành công. Trả `ResponseEntity.notFound()`.

**Hai phương thức cùng đường dẫn** (`brokenMapping/Main.java`):

@@out brokenMapping.txt

Lỗi hiện ngay lúc khởi động. Tách đường dẫn, hoặc dùng tham số để phân biệt.

Hai lỗi khác: **đưa thẳng thực thể lưu trữ ra JSON** (lộ trường nội bộ), và **dùng GET để thay đổi dữ liệu** (trình duyệt và bộ đệm được phép gọi lại GET).

# Tóm tắt

- `@RestController` trả body JSON.
- `@PathVariable`, `@RequestParam`, `@RequestBody` lấy dữ liệu vào.
- Mã trạng thái nói kết quả: 200, 201, 204, 400, 404.
- Body vào và body ra là kiểu riêng.

Bài tiếp theo: `005-mini-project-starter-api`.
=====QUIZ
# Quiz: REST API

Trả lời mà không mở lại bài.

1. `@RestController` khác `@Controller` ở đâu?
2. Ba annotation lấy dữ liệu từ request?
3. Tạo mới thành công trả mã nào và header nào?
4. `ResponseEntity.of(Optional.empty())` cho gì?
5. Body JSON cụt. Ai trả 400?
6. `PUT` thiếu trường `email`. Kết quả?
7. Trả `null` khi không tìm thấy có vấn đề gì?
8. Vì sao tách `NewBook` khỏi `Book`?

<details><summary>Đáp án gợi ý</summary>

1. Giá trị trả về là body, không phải tên view.
2. `@PathVariable`, `@RequestParam`, `@RequestBody`.
3. 201 và `Location`.
4. 404.
5. Spring, trước khi gọi phương thức.
6. `email` thành `null`. Sai thường gặp: giữ giá trị cũ.
7. Trả 200 rỗng, khách không biết là không có.
8. Khách không được đặt `id` và trường do server quản.

</details>
