title: Lambda: truyền hành vi như truyền dữ liệu
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/package-summary.html

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại một lớp vô danh thành lambda.
2. Nói được functional interface là gì, và chọn đúng giữa `Predicate`, `Function`, `Consumer`, `Supplier`.
3. Viết phương thức nhận hành vi làm tham số.
4. Dùng method reference khi nó dễ đọc hơn, và sửa lỗi "effectively final".

# Giải thích

Bài 027 truyền `Student::score` vào `comparing`. Bạn đã truyền một **hành vi** cho phương thức khác. Trước Java 8, muốn làm vậy phải viết cả một lớp vô danh dài năm dòng.

**Lambda** là cách viết gọn cho một đối tượng chỉ có **một** hành vi:

```text
word -> word.contains(" ")
 │       └─ thân: một biểu thức, giá trị của nó được trả về
 └─ tham số
```

Thân nhiều dòng thì dùng `{ }` và phải viết `return`. Nhiều tham số thì có ngoặc: `(a, b) -> a + b`. Không có tham số: `() -> ...`.

## Functional interface

Lambda không tự có kiểu. Nó phải được gán vào một **functional interface**, tức interface có đúng **một** phương thức trừu tượng. Tham số và kiểu trả về lấy từ phương thức đó. Thư viện có sẵn các loại hay dùng:

| Interface | Phương thức | Ý nghĩa |
|---|---|---|
| `Predicate<T>` | `test(T)` trả về `boolean` | giữ hay bỏ? |
| `Function<T, R>` | `apply(T)` trả về `R` | biến T thành R |
| `Consumer<T>` | `accept(T)` | làm gì đó, không trả về |
| `Supplier<T>` | `get()` | tạo ra T khi được hỏi |
| `UnaryOperator<T>` | `apply(T)` trả về `T` | biến T thành T |

Có các bản cho kiểu nguyên thủy như `IntPredicate`, `ToIntFunction<T>`, để không phải đóng gói số.

## Method reference

Khi lambda chỉ gọi đúng một phương thức có sẵn, viết `Lớp::phươngThức`. `word -> word.length()` thành `String::length`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từ lớp vô danh tới lambda

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

Hai lần gọi đầu làm cùng một việc. `filter` viết một lần, còn **điều kiện** do nơi gọi quyết định.

### Các interface có sẵn

@@code BuiltIn.java

Kết quả của `BuiltIn.java`:

@@out BuiltIn.java

`negate`, `and`, `or`, `andThen` ghép các hành vi nhỏ thành hành vi lớn hơn.

### Bốn dạng method reference

@@code MethodReferences.java

Kết quả của `MethodReferences.java`:

@@out MethodReferences.java

| Dạng | Tương đương |
|---|---|
| `Product::parse` (static) | `text -> Product.parse(text)` |
| `Product::name` (của phần tử) | `product -> product.name()` |
| `Product::new` | `text -> new Product(text)` |
| `prefix::concat` (của đối tượng có sẵn) | `text -> prefix.concat(text)` |

## Cùng làm (We Do): tự viết `map`

```java
static <T, R> List<R> map(List<T> items, ____ change) {
    List<R> result = new ArrayList<>();
    for (T item : items) {
        result.add(change.____(item));
    }
    return result;
}

map(List.of("trà", "bánh"), word -> ____);   // [TRÀ, BÁNH]
map(List.of("trà", "bánh"), ____);           // [3, 4]
```

Gợi ý: hành vi này nhận một thứ và trả về thứ khác. Đó là interface nào trong bảng?

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. Tự khai báo functional interface `Discount` nhận giá và trả về giá sau giảm. Thêm `percent(10)` tạo giảm giá theo phần trăm, và `then` để ghép hai giảm giá.
2. `calculate(a, symbol, b)`: thay chuỗi `if` hoặc `switch` bằng một `Map` từ ký hiệu sang phép tính.
3. `orElse(value, fallback)`: chỉ chạy `fallback` khi `value` là `null`. Vì sao nhận `Supplier<T>` thay vì `T`?
4. `all(rules)`: ghép nhiều điều kiện thành một.

@@code YouDo.java

@@out YouDo.java

`@FunctionalInterface` không bắt buộc, nhưng nó làm trình biên dịch báo lỗi nếu ai đó thêm phương thức trừu tượng thứ hai. Bài 3: truyền `T` thì giá trị dự phòng phải được tính trước, dù có dùng hay không.

# Lỗi hay gặp

1. **Sửa biến bên ngoài trong lambda** (`BrokenCapture.java`):

@@out BrokenCapture.java

   Lambda chỉ đọc được biến không bao giờ bị gán lại (*effectively final*). Muốn cộng dồn thì dùng vòng lặp, hoặc `stream().mapToInt(...).sum()` ở bài 029. Đừng lách bằng mảng một phần tử.

2. **Lỗi checked trong lambda** (`BrokenChecked.java`):

@@out BrokenChecked.java

   `Function.apply` không khai báo `throws`. Viết một phương thức riêng bắt `IOException` và ném lại `UncheckedIOException`, rồi dùng method reference tới nó.

3. **Tưởng lambda chạy lúc tạo**, và **nhầm `andThen` với `compose`** (`Misconceptions.java`):

@@out Misconceptions.java

   `andThen` chạy cái đang có trước; `compose` chạy cái truyền vào trước.

4. **Lambda dài hai mươi dòng.** Tách ra thành phương thức có tên rồi dùng method reference. Tên phương thức chính là lời giải thích.

# Tóm tắt

- Lambda là đối tượng của một functional interface, viết gọn.
- `Predicate` hỏi, `Function` biến đổi, `Consumer` tiêu thụ, `Supplier` tạo ra.
- Method reference khi lambda chỉ gọi một phương thức.
- Biến bên ngoài dùng trong lambda không được gán lại.

Bài tiếp theo: `029-streams`, ghép các hành vi nhỏ thành dây chuyền xử lý dữ liệu.
=====QUIZ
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
