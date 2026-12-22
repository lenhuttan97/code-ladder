# Quiz: Stream và Optional

Trả lời mà không mở lại bài.

1. Xếp vào trung gian hay cuối: `map`, `count`, `filter`, `toList`, `sorted`, `findFirst`.
2. Đoán những gì được in: `Stream.of(1, 2, 3).filter(n -> { System.out.println(n); return n > 1; });`
3. Viết pipeline: tổng tiền các đơn của khách "Lan" trong `List<Order>`.
4. `map` và `flatMap` khác nhau thế nào? Cho ví dụ cần `flatMap`.
5. `findUser(id).get()` nguy hiểm ở đâu? Viết lại để trả về "Khách" khi không có.
6. `Collectors.toMap(User::city, u -> u)` ném `IllegalStateException` trên dữ liệu thật. Vì sao?
7. Với `[1..1000]`, `filter(chẵn).map(bình phương).findFirst()` xét bao nhiêu phần tử?
8. Phương thức `List<Order> findOrders(...)` không tìm thấy gì. Nên trả về `null`, `Optional.empty()` hay danh sách rỗng?

<details><summary>Đáp án gợi ý</summary>

1. Trung gian: `map`, `filter`, `sorted`. Cuối: `count`, `toList`, `findFirst`.
2. Không in gì: thiếu bước cuối.
3. `orders.stream().filter(o -> o.customer().equals("Lan")).mapToInt(Order::total).sum()`.
4. `flatMap` nhận hàm trả về stream rồi nối tất cả lại. Danh sách đơn, mỗi đơn nhiều sản phẩm.
5. Rỗng thì ném `NoSuchElementException`. `findUser(id).map(User::name).orElse("Khách")`.
6. Hai người cùng thành phố, tức trùng khóa. Dùng `groupingBy` hoặc hàm gộp.
7. Hai: 1 bị loại, 2 là đáp án.
8. Danh sách rỗng.

</details>
