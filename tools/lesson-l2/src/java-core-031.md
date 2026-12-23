title: Mini-project: bộ xử lý dữ liệu bán hàng
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Collectors.html

# Mục tiêu

Sau bài này, người học làm được:

1. Mô hình hóa dữ liệu bằng record có kiểm tra.
2. Viết bộ đọc dùng generics và lambda, dùng lại được cho loại dữ liệu khác.
3. Viết báo cáo bằng stream: gom nhóm, xếp hạng, tìm lớn nhất.
4. Báo lại dòng hỏng kèm lý do thay vì dừng hoặc im lặng.

# Giải thích

Đầu vào là CSV bán hàng, có vài dòng hỏng như dữ liệu thật:

```text
2026-01-05,Huế,trà,10,30000
hỏng rồi
2026-02-02,Huế,trà,-1,30000
```

Yêu cầu: tổng tiền theo tháng và theo cửa hàng, sản phẩm bán chạy của một cửa hàng, đơn lớn nhất, và danh sách dòng bị bỏ kèm lý do.

## Công cụ cho từng phần

Tự trả lời trước khi nhìn cột phải:

| Phần | Công cụ | Bài |
|---|---|---|
| một dòng bán hàng | `record` có constructor kiểm tra | 030 |
| đọc mọi loại CSV | phương thức generic nhận `Function<String, T>` | 026, 028 |
| gom theo tiêu chí bất kỳ | `Function<Sale, K>` và `groupingBy` | 028, 029 |
| xếp hạng | `Comparator` hai tiêu chí | 027 |
| đơn lớn nhất, có thể không có | `Optional` | 029 |

Ý chính: `totalBy(sales, Sale::month)` và `totalBy(sales, Sale::shop)` dùng **chung** một phương thức. Tiêu chí gom là tham số.

# Ví dụ

## Ví dụ mẫu (I Do): `SalesReport.java`

@@code SalesReport.java

Kết quả của `SalesReport.java`:

@@out SalesReport.java

Lý do của từng quyết định:

- `Sale` tự từ chối số lượng âm, nên không nơi nào trong báo cáo phải kiểm tra lại.
- `parse` chỉ biết "một dòng thành một `T`". Nó lo đánh số dòng và gom lỗi. `parseSale` lo ý nghĩa của các cột.
- Bắt `IllegalArgumentException`: `NumberFormatException` là lớp con của nó, nên chữ `hai` cũng được bắt. Lỗi khác, như `NullPointerException`, vẫn nổ ra vì đó là bug.
- `(long) quantity * unitPrice` ép kiểu **trước** khi nhân.
- `TreeMap` để tháng luôn in theo thứ tự.

## Cùng làm (We Do): doanh thu theo sản phẩm từ 200 000 trở lên

Dùng lại các phương thức có sẵn, không viết vòng lặp:

```java
totalBy(sales, ____).entrySet().stream()
        .filter(entry -> ____)
        .forEach(entry -> System.out.println(entry.getKey() + " " + entry.getValue()));
```

Gợi ý: ngưỡng áp lên **tổng** của sản phẩm, không phải lên từng dòng. Vậy lọc trước hay sau khi gom?

Đáp án: `Sale::product`, `entry.getValue() >= 200_000`. Lọc sau khi gom, giống `HAVING` trong SQL.

## Tự làm (You Do)

1. Viết các phép kiểm tra cho `parse`, `totalBy`, `topProducts`, `largest`. Nghĩ tới: dòng trống, dòng hỏng, danh sách rỗng, hai sản phẩm bằng tổng, số rất lớn.
2. Đọc một loại CSV khác, `mã,tên khách,thành phố`, bằng chính phương thức `parse`. Phải viết thêm những gì?
3. Thêm `averageBy(sales, key)`. Có thể gộp với `totalBy` thành một phương thức nhận `Collector` không?

Lời giải bài 1 (`Checks.java`):

@@code Checks.java

`run.sh` biên dịch nó cùng `SalesReport.java`. Bài 035 sẽ thay hàm `check` tự viết bằng JUnit. Bài 2: một record `Customer` và một phương thức `parseCustomer`; `parse` không đổi. Bài 3: có, `groupBy(sales, key, collector)`.

# Lỗi hay gặp

@@code Misconceptions.java

Kết quả của `Misconceptions.java`:

@@out Misconceptions.java

1. **Ép kiểu sau khi đã tràn.** `(long) (a * b)` ép một con số đã sai.
2. **`split(",")` bỏ các cột trống ở cuối.** Dòng thiếu dữ liệu có số cột khác hẳn. Thêm tham số `-1`.
3. **`catch` rỗng.** Tổng thiếu một dòng mà không ai biết. Luôn đếm và báo.
4. **Một phương thức vừa đọc, vừa tính, vừa in.** Không thể kiểm tra riêng từng phần. Phương thức tính toán nên trả về giá trị; chỉ `main` in.

CSV thật còn có dấu phẩy nằm trong dấu nháy (`"Trà, sữa"`). `split` không xử lý được; dự án thật dùng thư viện đọc CSV.

# Tóm tắt

- Dữ liệu sai bị chặn ngay ở constructor của record.
- Phần thay đổi (đọc dòng thế nào, gom theo gì) thành tham số kiểu `Function`.
- Gom rồi lọc khác với lọc rồi gom.
- Dòng hỏng được giữ lại cùng lý do.

Bài tiếp theo: `032-maven`, để công cụ lo thư viện, biên dịch và test.
=====QUIZ
# Quiz: Bộ xử lý dữ liệu

Trả lời mà không mở lại bài.

1. Vì sao kiểm tra số lượng dương nằm trong constructor của `Sale`?
2. `parse` nhận `Function<String, T>`. Điều đó cho phép làm gì mà không sửa `parse`?
3. Viết lời gọi `totalBy` để có tổng theo sản phẩm.
4. Vì sao chỉ bắt `IllegalArgumentException` mà không bắt `Exception`?
5. `(long) (quantity * price)` sai ở đâu?
6. "Sản phẩm có tổng trên 1 triệu" và "các đơn trên 1 triệu, gom theo sản phẩm" khác nhau thế nào khi viết bằng stream?
7. `largest` trả về `Optional<Sale>`. Khi nào nó rỗng?
8. Dòng `2026-01-01,a,b,1,` (thiếu giá). `split(",")` và `split(",", -1)` cho mấy cột?

<details><summary>Đáp án gợi ý</summary>

1. Không thể tồn tại một `Sale` sai, nên các phương thức khác không phải kiểm tra lại.
2. Đọc loại dữ liệu khác, chỉ cần viết hàm chuyển một dòng.
3. `totalBy(sales, Sale::product)`.
4. Đó là lỗi dữ liệu đã lường trước. Bắt hết sẽ giấu luôn bug trong code.
5. Phép nhân tràn ở kiểu `int` trước khi ép. Viết `(long) quantity * price`.
6. Cái đầu gom rồi lọc trên tổng; cái sau lọc từng đơn rồi mới gom.
7. Khi danh sách không có đơn nào.
8. 4 và 5.

</details>
