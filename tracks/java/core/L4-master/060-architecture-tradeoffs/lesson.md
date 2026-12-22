---
title: ""Trade-off kiến trúc: monolith, monolith chia module, microservice""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L3-senior/040-layering-and-dto
  - tracks/java/core/L4-master/058-testing-strategy
status: verified
scene3d: null
sources:
  - https://github.com/Snailclimb/JavaGuide
  - https://martinfowler.com/bliki/MonolithFirst.html
  - https://martinfowler.com/articles/microservice-trade-offs.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/jdk.httpserver/module-summary.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. So ba kiểu kiến trúc bằng chi phí đo được, không bằng tên gọi.
2. Tính ảnh hưởng của một chuỗi dịch vụ lên độ sẵn sàng.
3. Giữ ranh giới module bên trong một ứng dụng.
4. Nêu điều kiện cụ thể để tách một phần ra thành dịch vụ.

# Giải thích

Bài 058 test từng mức, bài 059 đặt phân quyền cạnh dữ liệu. Câu hỏi còn lại là chia hệ thống thành mấy phần, và ranh giới nằm ở đâu.

## Ba lựa chọn

- **Monolith**: một ứng dụng, một lần triển khai, mọi phần gọi nhau tự do.
- **Monolith chia module**: vẫn một lần triển khai, nhưng mỗi module chỉ nói chuyện qua interface, và có bảng dữ liệu riêng.
- **Microservice**: mỗi phần là một tiến trình, triển khai riêng, có cơ sở dữ liệu riêng, nói chuyện qua mạng.

## Điều thật sự thay đổi

Từ lựa chọn thứ hai sang thứ ba, ranh giới giữ nguyên; thứ thay đổi là lời gọi hàm trở thành lời gọi mạng. Bạn **được** triển khai và mở rộng độc lập. Bạn **trả** bằng độ trễ, kiểu lỗi mới, và mất giao dịch chung.

# Ví dụ

## Ví dụ mẫu (I Do): đo cái giá của một lời gọi

`CallCost` hỏi giá sản phẩm theo hai cách: gọi phương thức, và gọi HTTP tới một máy chủ **trên cùng máy**.

`CallCost.java`:

```java
// Run with: java -Dsun.net.httpserver.nodelay=true CallCost
import com.sun.net.httpserver.HttpServer;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.concurrent.Executors;

/** The same question asked inside one process and over HTTP on one machine. */
public class CallCost {
    interface Prices {
        long price(int product) throws Exception;
    }

    static long bestNanosPerCall(Prices prices, int calls) throws Exception {
        long best = Long.MAX_VALUE;
        for (int round = 0; round < 5; round++) {
            long sum = 0;
            long start = System.nanoTime();
            for (int product = 0; product < calls; product++) {
                sum += prices.price(product);
            }
            best = Math.min(best, (System.nanoTime() - start) / calls);
            if (sum == 0) {
                throw new AssertionError();
            }
        }
        return best;
    }

    public static void main(String[] args) throws Exception {
        Prices local = product -> 100L + product % 7;
        HttpServer server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.setExecutor(Executors.newVirtualThreadPerTaskExecutor());
        server.createContext("/price", exchange -> {
            byte[] body = "103".getBytes();
            exchange.sendResponseHeaders(200, body.length);
            exchange.getResponseBody().write(body);
            exchange.close();
        });
        server.start();
        try (HttpClient client = HttpClient.newHttpClient()) {
            URI uri = URI.create("http://localhost:" + server.getAddress().getPort() + "/price");
            HttpRequest request = HttpRequest.newBuilder(uri).build();
            Prices remote = product ->
                    Long.parseLong(client.send(request, HttpResponse.BodyHandlers.ofString()).body());
            long localNanos = Math.max(1, bestNanosPerCall(local, 1_000_000));
            long remoteNanos = bestNanosPerCall(remote, 500);
            if (args.length > 0) {
                System.out.printf("in process: %,d ns, HTTP on one machine: %,d ns%n", localNanos, remoteNanos);
            }
            System.out.println("HTTP is more than 1000 times slower: " + (remoteNanos > 1_000 * localNanos));
        } finally {
            server.stop(0);
        }
    }
}
```

```
HTTP is more than 1000 times slower: true
```

Con số đo trên một máy (JDK 21):

```
in process: 1 ns, HTTP on one machine: 141,022 ns
```

0,14 mili giây nghe rất nhỏ. Giờ xét một trang danh sách 50 sản phẩm, code lấy giá từng cái trong vòng lặp: 7 ms trong cùng máy, và nếu mỗi vòng qua mạng nội bộ mất 1 ms thì thành 50 ms. Trước khi tách, vòng lặp đó miễn phí nên không ai để ý. Tách dịch vụ buộc phải thiết kế lại lời gọi: hỏi 50 giá trong một lần.

## Cái giá của chuỗi dịch vụ

`Availability.java`:

```java
public class Availability {
    static double chain(double each, int services) {
        return Math.pow(each, services);
    }

    public static void main(String[] args) {
        for (int services : new int[] {1, 5, 20}) {
            double up = chain(0.999, services);
            System.out.printf("%2d services in a chain: %.2f%% up, %.0f minutes down a month%n",
                    services, up * 100, (1 - up) * 30 * 24 * 60);
        }
    }
}
```

```
 1 services in a chain: 99.90% up, 43 minutes down a month
 5 services in a chain: 99.50% up, 216 minutes down a month
20 services in a chain: 98.02% up, 856 minutes down a month
```

Mỗi dịch vụ chạy tốt 99,9% thời gian. Một yêu cầu phải đi qua 20 dịch vụ nối tiếp thì hỏng khoảng 14 giờ mỗi tháng, dù không dịch vụ nào tệ đi. Cách giảm: bớt phụ thuộc đồng bộ, dùng bản sao dữ liệu cục bộ, hoặc chuyển qua hàng đợi.

Phép tính giả định các dịch vụ hỏng độc lập. Thực tế chúng hay hỏng cùng nhau, nên hãy coi đây là ước lượng.

## Ranh giới không cần mạng

`ModularShop.java`:

```java
import java.util.HashMap;
import java.util.Map;

/** One process, two modules. Orders knows only the Stock interface, never the map behind it. */
public class ModularShop {
    interface Stock {
        boolean take(String product, int quantity);
    }

    static final class StockModule implements Stock {
        private final Map<String, Integer> amounts = new HashMap<>(Map.of("tea", 3));

        @Override
        public boolean take(String product, int quantity) {
            int left = amounts.getOrDefault(product, 0) - quantity;
            if (left < 0) {
                return false;
            }
            amounts.put(product, left);
            return true;
        }
    }

    static final class OrdersModule {
        private final Stock stock;
        private int orders;

        OrdersModule(Stock stock) {
            this.stock = stock;
        }

        String order(String product, int quantity) {
            return stock.take(product, quantity) ? "order " + ++orders : "not enough " + product;
        }
    }

    public static void main(String[] args) {
        OrdersModule orders = new OrdersModule(new StockModule());
        System.out.println(orders.order("tea", 2));
        System.out.println(orders.order("tea", 2));
    }
}
```

```
order 1
not enough tea
```

`OrdersModule` chỉ biết `Stock`. Ngày nào kho cần tách ra, bạn viết một bản cài đặt gọi HTTP và phần đặt hàng giữ nguyên. Ngược lại, nếu hôm nay `OrdersModule` đọc thẳng bảng của kho thì tách thành dịch vụ cũng không gỡ được mối nối đó.

Để ranh giới không mòn dần, hãy cho máy canh: package riêng với class không `public`, JPMS (bài 050), hoặc một test kiến trúc.

## Cùng làm (We Do): câu trả lời bị mất

Dịch vụ đơn hàng gọi dịch vụ kho "trừ 2". Kho trừ xong, nhưng câu trả lời mất trên đường. Bên gọi thử lại.

`LostReply.java`:

```java
import java.util.HashSet;
import java.util.Set;

/** The stock service did the work, but its answer got lost. The caller tries again. */
public class LostReply {
    static class StockService {
        int left = 10;
        private final Set<String> done = new HashSet<>();

        void take(int quantity) {
            left -= quantity;
        }

        void takeOnce(String orderId, int quantity) {
            if (done.add(orderId)) {
                left -= quantity;
            }
        }
    }

    public static void main(String[] args) {
        StockService plain = new StockService();
        plain.take(2);
        plain.take(2);
        System.out.println("retry without an id: " + plain.left + " left");

        StockService safe = new StockService();
        safe.takeOnce("order-1", 2);
        safe.takeOnce("order-1", 2);
        System.out.println("retry with an id:    " + safe.left + " left");
    }
}
```

Dự đoán hai con số trước khi xem:

```
retry without an id: 6 left
retry with an id:    8 left
```

```
Trong monolith, chuyện này có xảy ra không?   ____
Vì sao mã đơn giải quyết được?                ____
Ai phải nhớ mã đơn đã xử lý, và nhớ ở đâu?    ____
```

Đáp án: không, vì hai việc nằm trong một giao dịch, cùng xong hoặc cùng hủy; lần thứ hai có cùng mã nên bị bỏ qua (**idempotent**); dịch vụ kho, trong cơ sở dữ liệu, cùng giao dịch với việc trừ kho, chứ không phải trong một `Set` ở bộ nhớ.

## Khi nào nên tách?

Tách khi trả lời "có" cho ít nhất một câu, kèm bằng chứng:

1. Hai nhóm thường xuyên chặn nhau lúc phát hành?
2. Một phần cần tài nguyên khác hẳn, ví dụ xử lý video cần GPU?
3. Một phần phải sống khi phần còn lại chết?
4. Có yêu cầu pháp lý buộc cô lập dữ liệu?

"Code đang rối" không nằm trong danh sách. Tách một mớ rối tạo ra mớ rối có thêm mạng ở giữa.

## Tự làm (You Do)

1. Một yêu cầu gọi 5 dịch vụ, mỗi dịch vụ 99,95%. Tính độ sẵn sàng. Nếu ba trong năm chuyển sang hàng đợi thì sao?
2. Chọn một ứng dụng của bạn, vẽ các module và đánh dấu mọi chỗ module này đọc bảng của module kia. Sửa một chỗ thành lời gọi qua interface.
3. Viết bản ghi quyết định nửa trang: giữ monolith, chia module, hay tách một phần. Gồm bằng chứng, cái giá chấp nhận, điều kiện xem lại.

Bài 1: 0,9995⁵ ≈ 99,75%; còn hai dịch vụ đồng bộ thì khoảng 99,90%, chưa tính bản thân hàng đợi.

# Lỗi hay gặp

## 1. Bắt đầu bằng 12 microservice

Ranh giới đúng chỉ lộ ra sau khi hiểu nghiệp vụ. Dời ranh giới giữa hai module là một lần refactor; giữa hai dịch vụ là di chuyển dữ liệu, đổi API và phối hợp hai nhóm. Sửa: chia module trước.

## 2. Nhiều dịch vụ, một cơ sở dữ liệu chung

Đổi một cột phải triển khai cùng lúc năm dịch vụ. Bạn trả giá của microservice mà không nhận được sự độc lập. Sửa: mỗi dịch vụ sở hữu dữ liệu của mình.

## 3. Dùng class chung giữa các dịch vụ

Thư viện `common-model` chứa mọi DTO khiến các dịch vụ phải nâng cấp cùng nhau. Sửa: mỗi bên khai báo phần mình cần, và có contract test (bài 058).

## 4. Bê kiến trúc của công ty lớn về

Họ có hàng trăm nhóm và cả đội lo nền tảng. Sửa: so với số người và lưu lượng của **mình**.

# Tóm tắt

- Lời gọi mạng đắt hơn lời gọi hàm nhiều bậc, và có thể hỏng nửa chừng.
- Chuỗi đồng bộ nhân các xác suất hỏng lại với nhau.
- Ranh giới tốt có thể nằm trong một tiến trình.
- Thử lại cần mã định danh để không làm hai lần.
- Tách khi có bằng chứng về phát hành, tài nguyên, độ sẵn sàng hoặc pháp lý.

Bài tiếp theo: `061-capstone-teaching`, dạy lại một ý khó của Java.
