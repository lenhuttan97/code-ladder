---
title: "Mini-project: REST API cơ bản"
track: java/spring-boot
level: L1
prereqs:
  - tracks/java/spring-boot/L1-junior/001-spring-boot-starters
  - tracks/java/spring-boot/L1-junior/002-spring-boot-autoconfig-conditions
  - tracks/java/spring-boot/L1-junior/003-spring-boot-config
  - tracks/java/spring-boot/L1-junior/004-spring-boot-rest
status: verified
scene3d: null
sources:
  - https://docs.spring.io/spring-boot/
  - https://docs.spring.io/spring-boot/reference/using/build-systems.html  # starter
  - https://docs.spring.io/spring-boot/reference/features/external-config.html  # application.yaml, profile, @ConfigurationProperties
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép starter, cấu hình, profile và REST thành một dịch vụ mượn sách.
2. Đặt luật nghiệp vụ trong service, mã trạng thái trong controller.
3. Dùng profile để nạp dữ liệu mẫu.
4. Nhận ra lỗi tranh chấp khi nhiều request cùng lúc.

# Giải thích

Bốn bài trước đủ cho một API nhỏ. Điểm mới duy nhất là **chia việc giữa hai lớp**:

```text
LibraryController   đọc request, chọn mã trạng thái
Library (service)   giữ luật, trả một kết quả có tên
```

Service không biết HTTP. Nó trả `LENT`, `NO_SUCH_BOOK`, `ALREADY_LENT`, `LIMIT_REACHED`; controller đổi mỗi giá trị thành một mã.

| Việc | Đường dẫn | Mã |
|---|---|---|
| xem sách | `GET /books` | 200 |
| thêm sách | `POST /books` | 201 |
| mượn | `POST /loans` | 201, 404, 409 |
| trả | `DELETE /loans/{id}` | 204, 404 |

409 (*Conflict*) nghĩa là yêu cầu hợp lệ nhưng trạng thái hiện tại không cho phép.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): thư viện nhỏ

Cấu hình: cổng, giới hạn mượn, và dữ liệu mẫu chỉ ở profile `demo-data`.

`demo/resources/application.yaml`:

```yaml
server:
  port: 0
library:
  loan-limit: 2
---
spring:
  config:
    activate:
      on-profile: demo-data
library:
  seed:
    - Học SQL
    - Học Git
```

`demo/LibraryProperties.java`:

```java
package demo;

import java.util.List;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.bind.DefaultValue;

@ConfigurationProperties("library")
record LibraryProperties(@DefaultValue("3") int loanLimit, @DefaultValue List<String> seed) {}
```

`demo/Application.java`:

```java
package demo;

import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@SpringBootApplication
@EnableConfigurationProperties(LibraryProperties.class)
class Application {}
```

Dữ liệu và luật:

`demo/Book.java`:

```java
package demo;

record Book(long id, String title, String borrower) {}
```

`demo/Library.java`:

```java
package demo;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;

@Service
class Library {
    enum Result { LENT, NO_SUCH_BOOK, ALREADY_LENT, LIMIT_REACHED }

    private final Map<Long, Book> books = new LinkedHashMap<>();
    private final LibraryProperties properties;

    Library(LibraryProperties properties) {
        this.properties = properties;
        properties.seed().forEach(this::add);
    }

    synchronized Book add(String title) {
        var book = new Book(books.size() + 1, title, null);
        books.put(book.id(), book);
        return book;
    }

    synchronized List<Book> all() {
        return new ArrayList<>(books.values());
    }

    synchronized Result lend(long bookId, String borrower) {
        Book book = books.get(bookId);
        if (book == null) {
            return Result.NO_SUCH_BOOK;
        }
        if (book.borrower() != null) {
            return Result.ALREADY_LENT;
        }
        long held = books.values().stream().filter(b -> borrower.equals(b.borrower())).count();
        if (held >= properties.loanLimit()) {
            return Result.LIMIT_REACHED;
        }
        books.put(bookId, new Book(bookId, book.title(), borrower));
        return Result.LENT;
    }

    synchronized boolean giveBack(long bookId) {
        Book book = books.get(bookId);
        if (book == null || book.borrower() == null) {
            return false;
        }
        books.put(bookId, new Book(bookId, book.title(), null));
        return true;
    }
}
```

`synchronized` làm cho "kiểm tra rồi ghi" thành một bước, vì service là một đối tượng cho mọi luồng.

`demo/LibraryController.java`:

```java
package demo;

import java.util.List;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
class LibraryController {
    record NewBook(String title) {}

    record Loan(long bookId, String borrower) {}

    private final Library library;

    LibraryController(Library library) {
        this.library = library;
    }

    @GetMapping("/books")
    List<Book> books() {
        return library.all();
    }

    @PostMapping("/books")
    ResponseEntity<Book> add(@RequestBody NewBook request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(library.add(request.title()));
    }

    @PostMapping("/loans")
    ResponseEntity<Map<String, String>> lend(@RequestBody Loan loan) {
        Library.Result result = library.lend(loan.bookId(), loan.borrower());
        HttpStatus status = switch (result) {
            case LENT -> HttpStatus.CREATED;
            case NO_SUCH_BOOK -> HttpStatus.NOT_FOUND;
            case ALREADY_LENT, LIMIT_REACHED -> HttpStatus.CONFLICT;
        };
        return ResponseEntity.status(status).body(Map.of("result", result.name()));
    }

    @DeleteMapping("/loans/{bookId}")
    ResponseEntity<Void> giveBack(@PathVariable long bookId) {
        return library.giveBack(bookId) ? ResponseEntity.noContent().build() : ResponseEntity.notFound().build();
    }
}
```

`switch` không có `default`: thêm một kết quả mới mà quên xử lý thì trình biên dịch báo.

`demo/Main.java`:

```java
// Run with: java -Dspring.profiles.active=demo-data
package demo;

import org.springframework.boot.SpringApplication;

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/books");
            Http.call(context, "POST", "/loans", "{\"bookId\":1,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":1,\"borrower\":\"B\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":2,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "POST", "/books", "{\"title\":\"Học Docker\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":3,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "DELETE", "/loans/1");
            Http.call(context, "GET", "/books");
        }
    }
}
```

```
GET /books -> 200 [{"id":1,"title":"Học SQL","borrower":null},{"id":2,"title":"Học Git","borrower":null}]
POST /loans -> 201 {"result":"LENT"}
POST /loans -> 409 {"result":"ALREADY_LENT"}
POST /loans -> 201 {"result":"LENT"}
POST /books -> 201 {"id":3,"title":"Học Docker","borrower":null}
POST /loans -> 409 {"result":"LIMIT_REACHED"}
DELETE /loans/1 -> 204 
GET /books -> 200 [{"id":1,"title":"Học SQL","borrower":null},{"id":2,"title":"Học Git","borrower":"Code Ladder"},{"id":3,"title":"Học Docker","borrower":null}]
```

`Http.java` là phần gọi endpoint như ở bài 004. Đi theo từng dòng: mượn được; người thứ hai mượn cùng cuốn bị `ALREADY_LENT`; người thứ nhất đủ hai cuốn thì cuốn thứ ba bị `LIMIT_REACHED`; trả xong, sách trống lại.

## Cùng làm (We Do): thêm kết quả `NOT_YOURS`

Chỉ người mượn mới được trả. Điền:

```java
enum Result { LENT, NO_SUCH_BOOK, ALREADY_LENT, LIMIT_REACHED, ____ }

HttpStatus status = switch (result) {
    ...
    case NOT_YOURS -> HttpStatus.____;
};
```

Gợi ý: người gọi được nhận diện nhưng không có quyền với cuốn này.

Đáp án: `NOT_YOURS`, `FORBIDDEN`. Việc biết người gọi là ai cần xác thực, học sau.

## Tự làm (You Do)

1. Đếm số sách mỗi người đang mượn (`youDo1/`).
2. `GET /search?q=&limit=` với `limit` bị kẹp trong 1–50 (`youDo2/`).
3. Từ chối tựa rỗng bằng 400 (`youDo3/`). Bài 006 làm việc này bằng `@Valid`.

```
{B=1, Code Ladder=2}
```

```
GET /search?q=sql -> 200 ["Học SQL"]
GET /search?q=h&limit=1 -> 200 ["Học SQL"]
GET /search?q=h&limit=-5 -> 200 ["Học SQL"]
```

```
POST /books -> 200 Git
POST /books -> 400 
POST /books -> 400
```

# Lỗi hay gặp

**Kiểm tra rồi mới ghi, không khóa** (`misconceptionRace/Main.java`): hai luồng cùng thấy sách còn trống. Chương trình dùng `CyclicBarrier` để ép đúng thời điểm xấu đó, nên lần chạy nào cũng ra.

```java
package misconceptionRace;

import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.CyclicBarrier;

public class Main {
    static final Map<Long, String> borrowers = new HashMap<>();
    static final CyclicBarrier bothChecked = new CyclicBarrier(2);
    static int accepted;

    static void lend(String borrower) {
        try {
            boolean free = !borrowers.containsKey(1L);
            bothChecked.await(); // force the bad timing: both threads have checked before either writes
            if (free) {
                synchronized (borrowers) {
                    borrowers.put(1L, borrower);
                    accepted++;
                }
            }
        } catch (Exception error) {
            throw new IllegalStateException(error);
        }
    }

    public static void main(String[] args) throws InterruptedException {
        var first = new Thread(() -> lend("Code Ladder"));
        var second = new Thread(() -> lend("B"));
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("số lượt mượn được chấp nhận cho một cuốn: " + accepted);
    }
}
```

```
số lượt mượn được chấp nhận cho một cuốn: 2
```

Một cuốn sách, hai người mượn. Chỉ khóa lúc ghi là chưa đủ; kiểm tra và ghi phải nằm chung một khóa. Với database, đó là việc của giao dịch và ràng buộc.

**Cấu hình sai** (`brokenSeed/`):

```
NumberFormatException: For input string: "many"
```

Ba hiểu sai nữa: giữ dữ liệu trong `HashMap` và tưởng nó còn sau khi khởi động lại; để luật mượn trong controller nên không test được nếu thiếu HTTP; trả 200 kèm chữ "lỗi" thay vì mã trạng thái.

# Tóm tắt

- Controller lo HTTP, service lo luật.
- Kết quả có tên (enum) đổi thành mã trạng thái ở một chỗ.
- Profile nạp dữ liệu mẫu, `@ConfigurationProperties` giữ giới hạn.
- Kiểm tra và ghi phải cùng một khóa.

Bài tiếp theo: `006-spring-boot-validation`, xác thực đầu vào và lỗi theo chuẩn.
