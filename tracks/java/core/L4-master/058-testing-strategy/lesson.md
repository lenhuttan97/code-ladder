---
title: ""Chiến lược kiểm thử: chọn mức test cho từng rủi ro""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L2-mid/035-junit
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/object-oriented-programming-in-java
  - https://martinfowler.com/articles/practical-test-pyramid.html
  - https://martinfowler.com/bliki/ContractTest.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt test unit, integration và contract bằng rủi ro mà mỗi loại bắt được.
2. Viết một bộ kiểm tra chạy cho cả bản giả lẫn bản thật.
3. Quyết định số lượng test ở mỗi mức cho một hệ thống.
4. Nhận ra test xanh mà không bảo vệ gì.

# Giải thích

Bài 035 viết unit test bằng JUnit. Khi hệ thống có cơ sở dữ liệu, dịch vụ khác và hàng đợi, câu hỏi đổi thành: test cái gì, ở mức nào?

## Ba mức, ba loại rủi ro

| Mức | Bắt được | Không bắt được | Tốc độ |
|---|---|---|---|
| **Unit** | sai quy tắc nghiệp vụ | hai phần hiểu nhau sai | mili giây |
| **Integration** | sai SQL, sai cấu hình, sai định dạng HTTP | mọi trường hợp lẻ | giây |
| **Contract** | bản giả khác bản thật; bên gọi và bên phục vụ hiểu khác nhau | lỗi nghiệp vụ | mili giây tới giây |

Nhiều test unit, ít hơn ở integration, vài test đi hết hệ thống. Lý do không phải vì hình kim tự tháp đẹp: test càng rộng càng chậm và khi đỏ càng khó biết hỏng ở đâu.

## Bản giả là một lời hứa

Unit test dùng bản giả thay cho dịch vụ thật. Nó chỉ đáng tin khi bản giả cư xử **giống** bản thật. **Contract test** kiểm tra đúng điều đó: cùng một bộ câu hỏi, chạy cho cả hai.

# Ví dụ

Cửa hàng hỏi dịch vụ kho còn bao nhiêu hàng. JUnit không có sẵn trong JDK, nên để chạy không cần tải gì, các test ở đây là chương trình `main` với `assert` (`java -ea`). Trong dự án thật, dùng JUnit như bài 035.

## Ví dụ mẫu (I Do): một interface, hai bản cài đặt

`StockSource.java`:

```java
import java.io.IOException;

/** Contract: a known product returns its amount, an unknown one returns 0, failures throw IOException. */
interface StockSource {
    int amount(String product) throws IOException;
}
```

Dòng Javadoc là **hợp đồng**: sản phẩm lạ thì trả 0, hỏng thì ném `IOException`. Bản giả và bản thật:

`FakeStockSource.java`:

```java
import java.util.Map;

/** Used by the fast tests of everything that needs stock. */
record FakeStockSource(Map<String, Integer> amounts) implements StockSource {
    @Override
    public int amount(String product) {
        return amounts.getOrDefault(product, 0);
    }
}
```

`HttpStockSource.java`:

```java
import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;

/** Used in production. */
class HttpStockSource implements StockSource {
    private final HttpClient client;
    private final URI base;

    HttpStockSource(HttpClient client, URI base) {
        this.client = client;
        this.base = base;
    }

    @Override
    public int amount(String product) throws IOException {
        URI uri = base.resolve("/stock?product=" + URLEncoder.encode(product, StandardCharsets.UTF_8).replace("+", "%20"));
        HttpRequest request = HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(2)).build();
        try {
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            return switch (response.statusCode()) {
                case 200 -> Integer.parseInt(response.body().strip());
                case 404 -> 0;
                default -> throw new IOException("stock service answered " + response.statusCode());
            };
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new IOException("interrupted", error);
        }
    }
}
```

Quy tắc nghiệp vụ chỉ biết interface:

`Checkout.java`:

```java
import java.io.IOException;

/** The business rule. It knows nothing about HTTP. */
class Checkout {
    enum Answer { ACCEPTED, NOT_ENOUGH, TRY_LATER }

    private final StockSource stock;

    Checkout(StockSource stock) {
        this.stock = stock;
    }

    Answer order(String product, int quantity) {
        if (quantity <= 0) {
            throw new IllegalArgumentException("quantity must be positive, got " + quantity);
        }
        try {
            return stock.amount(product) >= quantity ? Answer.ACCEPTED : Answer.NOT_ENOUGH;
        } catch (IOException error) {
            return Answer.TRY_LATER;
        }
    }
}
```

**Mức unit**: nhiều trường hợp, kể cả lúc dịch vụ sập, không cần mạng.

`CheckoutTest.java`:

```java
import java.io.IOException;
import java.util.Map;

/** Unit level: many cases, no network. */
public class CheckoutTest {
    public static void main(String[] args) {
        Checkout checkout = new Checkout(new FakeStockSource(Map.of("tea", 3)));
        assert checkout.order("tea", 3) == Checkout.Answer.ACCEPTED;
        assert checkout.order("tea", 4) == Checkout.Answer.NOT_ENOUGH;
        assert checkout.order("cake", 1) == Checkout.Answer.NOT_ENOUGH;

        Checkout broken = new Checkout(product -> {
            throw new IOException("down");
        });
        assert broken.order("tea", 1) == Checkout.Answer.TRY_LATER;

        try {
            checkout.order("tea", 0);
            throw new AssertionError("0 must be rejected");
        } catch (IllegalArgumentException expected) {
            System.out.println("ok");
        }
    }
}
```

**Mức contract**: `check` hỏi cùng những câu cho cả hai bản. Bản thật nói chuyện với một máy chủ HTTP nhỏ dựng ngay trong test.

`StockSourceContractTest.java`:

```java
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.util.Map;

/** Contract level: the same checks for the fake and for the real implementation. */
public class StockSourceContractTest {
    static void check(StockSource source) throws IOException {
        assert source.amount("green tea") == 3 : source;
        assert source.amount("unknown") == 0 : source;
    }

    static HttpServer stockServer() throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/stock", exchange -> {
            String query = exchange.getRequestURI().getQuery();
            byte[] body = "3".getBytes();
            if (query.equals("product=broken")) {
                exchange.sendResponseHeaders(500, -1);
            } else if (query.equals("product=green tea")) {
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } else {
                exchange.sendResponseHeaders(404, -1);
            }
            exchange.close();
        });
        server.start();
        return server;
    }

    public static void main(String[] args) throws IOException {
        check(new FakeStockSource(Map.of("green tea", 3)));

        HttpServer server = stockServer();
        try (HttpClient client = HttpClient.newHttpClient()) {
            URI base = URI.create("http://localhost:" + server.getAddress().getPort());
            HttpStockSource http = new HttpStockSource(client, base);
            check(http);
            assert new Checkout(http).order("broken", 1) == Checkout.Answer.TRY_LATER;
        } finally {
            server.stop(0);
        }
        System.out.println("ok");
    }
}
```

Khi viết bài này, contract test đã bắt được một lỗi thật. `URLEncoder` đổi dấu cách thành `+`, còn máy chủ trong test đọc `+` là dấu cộng, nên `"green tea"` không tìm thấy. Mọi unit test vẫn xanh, vì bản giả không biết gì về URL. Đó là lý do có dòng `.replace("+", "%20")`.

Trong hệ thống thật, máy chủ trong test cũng là một bản giả của dịch vụ kho. Muốn chắc hơn, nhóm kho phải chạy bộ hợp đồng này trên dịch vụ của họ, hoặc hai bên dùng chung công cụ như Pact.

## Cùng làm (We Do): bản giả nói dối

`WrongFake.java`:

```java
import java.util.Map;

public class WrongFake {
    /** Throws for an unknown product, while the real service returns 0. */
    record Fake(Map<String, Integer> amounts) implements StockSource {
        @Override
        public int amount(String product) {
            return amounts.get(product);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(new Checkout(new Fake(Map.of("tea", 3))).order("cake", 1));
        } catch (NullPointerException error) {
            System.out.println("fake:     NullPointerException");
        }
        System.out.println("contract: " + new Checkout(new FakeStockSource(Map.of("tea", 3))).order("cake", 1));
    }
}
```

```
fake:     NullPointerException
contract: NOT_ENOUGH
```

```
Bản giả này vi phạm dòng nào của hợp đồng?            ____
Hậu quả nếu lập trình viên tin nó:                    ____
Test nào phát hiện được, chỉ cần thêm một dòng?       ____
```

Đáp án: "sản phẩm lạ trả 0"; họ sẽ thêm code bắt `NullPointerException` cho một chuyện không bao giờ xảy ra ở bản thật; gọi `check(new Fake(...))` trong contract test.

## Chọn mức test cho một hệ thống

Với mỗi rủi ro, hỏi: mức **thấp nhất** nào vẫn bắt được?

| Rủi ro | Mức |
|---|---|
| Giảm giá 20% làm tròn sai | unit |
| Câu SQL thiếu điều kiện | integration với cơ sở dữ liệu thật trong container |
| Dịch vụ kho đổi tên trường JSON | contract |
| Khách đăng nhập, đặt hàng, thanh toán được | một hai test đi hết hệ thống |
| Nút bấm bị che trên điện thoại | xem bằng mắt hoặc test trình duyệt |

## Tự làm (You Do)

1. Thêm trường hợp máy chủ trả lời chậm hơn 2 giây vào contract test. `Checkout` trả về gì?
2. Dịch vụ kho trả `"3 items"` thay vì `"3"`. `HttpStockSource` phản ứng thế nào? Có đúng hợp đồng không? Sửa và thêm test.
3. Lấy một dự án của bạn, liệt kê năm lỗi gần nhất tới tay người dùng. Mỗi lỗi, mức test thấp nhất nào bắt được?

Gợi ý bài 2: `parseInt` ném `NumberFormatException`, không phải `IOException`, nên lọt qua `catch` của `Checkout` và làm hỏng cả yêu cầu. Đổi nó thành `IOException` ngay trong `HttpStockSource`.

# Lỗi hay gặp

## 1. Mock mọi thứ rồi kiểm tra rằng mock được gọi

`verify(repository).save(order)` lặp lại đúng dòng code vừa viết. Đổi cách cài đặt thì test đỏ dù kết quả đúng. Sửa: kiểm tra kết quả quan sát được; dùng bản giả có trạng thái.

## 2. Thay cơ sở dữ liệu thật bằng một loại khác cho nhanh

Test chạy trên H2, production chạy PostgreSQL. Câu SQL qua test rồi hỏng khi triển khai. Sửa: chạy đúng sản phẩm, đúng phiên bản trong container, ví dụ bằng Testcontainers.

## 3. Dùng test đi hết hệ thống cho mọi trường hợp lẻ

500 kịch bản trình duyệt chạy 40 phút, mỗi ngày đỏ ngẫu nhiên vài cái, và mọi người học cách bỏ qua. Sửa: đẩy trường hợp lẻ xuống unit, giữ vài luồng chính.

## 4. Chạy theo phần trăm coverage

Coverage cho biết dòng nào **đã chạy**, không cho biết có ai **kiểm tra** kết quả hay không. Sửa: dùng nó để tìm vùng chưa được đụng tới, không dùng làm mục tiêu.

# Tóm tắt

- Mỗi mức test bắt một loại lỗi khác nhau; chọn mức thấp nhất bắt được rủi ro.
- Bản giả chỉ đáng tin khi cùng qua một bộ contract test với bản thật.
- Cơ sở dữ liệu trong test phải cùng loại với production.
- Coverage chỉ ra chỗ thiếu, không chứng minh chỗ đủ.

Bài tiếp theo: `059-security-basics`, những rủi ro mà test nghiệp vụ không nhìn thấy.
