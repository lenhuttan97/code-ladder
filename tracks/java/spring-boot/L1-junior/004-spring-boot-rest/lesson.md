---
title: "REST API đầu đến cuối"
track: java/spring-boot
level: L1
prereqs:
  - tracks/java/spring-boot/L1-junior/003-spring-boot-config
status: verified
scene3d: null
sources:
  - https://spring.io/guides/gs/rest-service/  # hướng dẫn controller trả JSON
  - https://docs.spring.io/spring-boot/reference/features/json.html  # Jackson 3 là mặc định, bean JsonMapper
video:
  youtube: null
  tiktok: null
---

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

`demo/Book.java`:

```java
package demo;

import java.time.LocalDate;

record Book(long id, String title, String author, LocalDate added) {}
```

`demo/NewBook.java`:

```java
package demo;

record NewBook(String title, String author) {}
```

`NewBook` tách khỏi `Book`: khách không được tự đặt `id` và ngày tạo.

`demo/BookRepository.java`:

```java
package demo;

import java.time.LocalDate;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.ConcurrentSkipListMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.stereotype.Repository;

@Repository
class BookRepository {
    private final Map<Long, Book> books = new ConcurrentSkipListMap<>();
    private final AtomicLong ids = new AtomicLong();

    BookRepository() {
        add("Học SQL", "Khách B");
    }

    Book add(String title, String author) {
        var book = new Book(ids.incrementAndGet(), title, author, LocalDate.of(2026, 1, 1));
        books.put(book.id(), book);
        return book;
    }

    List<Book> all() {
        return List.copyOf(books.values());
    }

    Optional<Book> find(long id) {
        return Optional.ofNullable(books.get(id));
    }

    boolean remove(long id) {
        return books.remove(id) != null;
    }
}
```

`demo/BookController.java`:

```java
package demo;

import java.net.URI;
import java.util.List;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/books")
class BookController {
    private final BookRepository books;

    BookController(BookRepository books) {
        this.books = books;
    }

    @GetMapping
    List<Book> list(@RequestParam(required = false) String author) {
        return books.all().stream().filter(b -> author == null || b.author().equals(author)).toList();
    }

    @GetMapping("/{id}")
    ResponseEntity<Book> get(@PathVariable long id) {
        return ResponseEntity.of(books.find(id));
    }

    @PostMapping
    ResponseEntity<Book> create(@RequestBody NewBook request) {
        Book book = books.add(request.title(), request.author());
        return ResponseEntity.created(URI.create("/books/" + book.id())).body(book);
    }

    @DeleteMapping("/{id}")
    ResponseEntity<Void> delete(@PathVariable long id) {
        return books.remove(id) ? ResponseEntity.noContent().build() : ResponseEntity.notFound().build();
    }
}
```

`Application` chỉ có `@SpringBootApplication`; `main` gọi lần lượt các endpoint bằng `Http.java`, vài dòng `HttpClient` in mã trạng thái (body lỗi mặc định có dấu thời gian nên được ẩn):

`demo/Application.java`:

```java
package demo;

import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
class Application {}
```

`demo/Main.java`:

```java
// Run with: java -Dserver.port=0
package demo;

import org.springframework.boot.SpringApplication;

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/books");
            Http.call(context, "GET", "/books?author=Code%20Ladder");
            Http.call(context, "GET", "/books/1");
            Http.call(context, "GET", "/books/99");
            Http.call(context, "POST", "/books", "{\"title\":\"Học Git\",\"author\":\"Code Ladder\"}");
            Http.call(context, "POST", "/books", "{\"title\":");
            Http.call(context, "DELETE", "/books/1");
            Http.call(context, "GET", "/books/1");
        }
    }
}
```

```
GET /books -> 200 [{"id":1,"title":"Học SQL","author":"Khách B","added":"2026-01-01"}]
GET /books?author=Code%20Ladder -> 200 []
GET /books/1 -> 200 {"id":1,"title":"Học SQL","author":"Khách B","added":"2026-01-01"}
GET /books/99 -> 404 
POST /books -> 201 Location: /books/2 {"id":2,"title":"Học Git","author":"Code Ladder","added":"2026-01-01"}
POST /books -> 400
DELETE /books/1 -> 204 
GET /books/1 -> 404
```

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

```
GET /stock/pen -> 200 12
GET /stock/book -> 404
```

## Tự làm (You Do)

1. `/sum?a=&b=` với `b` mặc định 0; xem chuyện gì khi thiếu `a` hoặc `a` là chữ (`youDo1/`).
2. `PUT /profile` thay cả hồ sơ. Chú ý trường bị thiếu trong body (`youDo2/`).
3. `POST /jobs` trả 202 bằng `@ResponseStatus`; thử GET cùng đường dẫn (`youDo3/`).

```
GET /sum?a=2&b=3 -> 200 {"a":2,"b":3,"total":5}
GET /sum?a=2 -> 200 {"a":2,"b":0,"total":2}
GET /sum -> 400
GET /sum?a=hai -> 400
```

```
PUT /profile -> 200 {"name":"Code Ladder","email":null}
GET /profile -> 200 {"name":"Code Ladder","email":null}
```

```
POST /jobs -> 202 
GET /jobs -> 405
```

`PUT` thay **toàn bộ**, nên `email` thiếu thành `null`. Muốn sửa một phần thì dùng `PATCH` và tự quyết trường nào giữ.

# Lỗi hay gặp

**Trả `null` cho "không tìm thấy"** (`misconceptionNull/Main.java`):

```
GET /books/99 -> 200
```

200 với body rỗng. Khách tưởng là thành công. Trả `ResponseEntity.notFound()`.

**Hai phương thức cùng đường dẫn** (`brokenMapping/Main.java`):

```
IllegalStateException: Ambiguous mapping. Cannot map 'bookController' method  brokenMapping.BookController#newest() to {GET [/books]}: There is already 'bookController' bean method brokenMapping.BookController#all() mapped.
```

Lỗi hiện ngay lúc khởi động. Tách đường dẫn, hoặc dùng tham số để phân biệt.

Hai lỗi khác: **đưa thẳng thực thể lưu trữ ra JSON** (lộ trường nội bộ), và **dùng GET để thay đổi dữ liệu** (trình duyệt và bộ đệm được phép gọi lại GET).

# Tóm tắt

- `@RestController` trả body JSON.
- `@PathVariable`, `@RequestParam`, `@RequestBody` lấy dữ liệu vào.
- Mã trạng thái nói kết quả: 200, 201, 204, 400, 404.
- Body vào và body ra là kiểu riêng.

Bài tiếp theo: `005-mini-project-starter-api`.
