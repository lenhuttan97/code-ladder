# Quiz: Lambda

Trả lời mà không mở lại bài.

1. Functional interface là gì? `Comparator` có phải không?
2. Chọn interface: (a) kiểm tra email hợp lệ; (b) đổi `Order` thành chuỗi; (c) ghi một dòng log; (d) tạo một id mới.
3. Viết lại bằng lambda: `new Function<Integer, Integer>() { public Integer apply(Integer n) { return n * n; } }`.
4. Đổi thành method reference: (a) `s -> s.trim()`; (b) `x -> System.out.println(x)`; (c) `name -> new User(name)`.
5. Vì sao đoạn này không biên dịch? Sửa.

   ```java
   int count = 0;
   names.forEach(n -> count++);
   ```

6. `f = n -> n + 1`, `g = n -> n * 10`. Tính `f.andThen(g).apply(2)` và `f.compose(g).apply(2)`.
7. `log(Supplier<String> message)` có lợi gì so với `log(String message)` khi mức log đang tắt?
8. Lambda gọi `Files.readString(path)` không biên dịch được dù code đúng. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Interface có đúng một phương thức trừu tượng. Có: chỉ `compare` là trừu tượng.
2. (a) `Predicate<String>`; (b) `Function<Order, String>`; (c) `Consumer<String>`; (d) `Supplier<...>`.
3. `n -> n * n`.
4. (a) `String::trim`; (b) `System.out::println`; (c) `User::new`.
5. `count` bị gán lại. Dùng `names.size()` hoặc `names.stream().filter(...).count()`.
6. 30; 21.
7. Chuỗi không được dựng khi không cần.
8. Nó ném `IOException` là checked, mà interface không khai báo `throws`.

</details>
