title: Generics: một lớp, nhiều kiểu, vẫn an toàn
+ https://docs.oracle.com/javase/tutorial/java/generics/index.html

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích generics chuyển lỗi sai kiểu từ lúc chạy sang lúc biên dịch thế nào.
2. Viết lớp generic và phương thức generic.
3. Giới hạn kiểu bằng `extends` khi cần gọi phương thức của nó.
4. Đọc `? extends T` và `? super T` trong thư viện, và biết khi nào dùng.

# Giải thích

Bài 025 viết `List<String>` ở khắp nơi. Phần trong `< >` là **tham số kiểu**: bạn viết lớp một lần với một kiểu chưa biết tên là `T`, và người dùng quyết định `T` là gì.

Không có generics, hộp đựng phải chứa `Object`. Lúc lấy ra bạn phải ép kiểu, và ép sai thì chương trình nổ khi đang chạy. Có generics, **trình biên dịch** kiểm tra giúp.

Tên thường gặp: `T` (type), `E` (element), `K` và `V` (key, value), `R` (result).

## Ba chỗ dùng

- Lớp: `class Box<T> { ... }`
- Phương thức: `static <T> T last(List<T> items)`. Phần `<T>` đứng **trước** kiểu trả về là chỗ khai báo.
- Giới hạn: `<T extends Comparable<T>>` nghĩa là "chỉ nhận kiểu biết so sánh với chính nó".

# Ví dụ

## Ví dụ mẫu (I Do)

### Lớp và phương thức generic

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

- `name.open()` trả về `String`, không phải ép kiểu.
- `map` khai báo thêm kiểu `R` của riêng nó: hộp chữ thành hộp số.
- `last` dùng cho mọi loại danh sách. Trình biên dịch tự suy ra `T` từ tham số.

### Cần so sánh thì phải giới hạn

@@code Bounded.java

Kết quả của `Bounded.java`:

@@out Bounded.java

Bỏ phần `extends Comparable<T>` thì `item.compareTo(...)` không biên dịch được, vì `T` có thể là bất cứ thứ gì.

### `? extends` và `? super`

`List<Integer>` **không phải** là `List<Number>`, dù `Integer` là `Number`. Nếu được phép, ta đã thêm được số `3.14` vào danh sách số nguyên. `BrokenInvariance.java` thử làm vậy:

@@out BrokenInvariance.java

Dấu hỏi nới lỏng quy tắc đó, mỗi loại cho một chiều:

@@code Wildcards.java

Kết quả của `Wildcards.java`:

@@out Wildcards.java

| Viết | Bạn được | Dùng khi tham số |
|---|---|---|
| `? extends Number` | **đọc** ra `Number` | cung cấp dữ liệu |
| `? super Integer` | **ghi** `Integer` vào | nhận dữ liệu |

Khi vừa đọc vừa ghi thì dùng đúng kiểu, không dấu hỏi.

## Cùng làm (We Do): cặp giá trị

```java
record Pair<____>(A first, B second) {
    Pair<____> swap() {
        return new Pair<>(____, ____);
    }
}

Pair<String, Integer> score = new Pair<>("Lan", 9);
int points = score.second();
```

Gợi ý: sau khi đổi chỗ, phần tử đầu có kiểu gì? (`record` là lớp dữ liệu ngắn gọn, học ở bài 030.)

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `Stack<T>` có `push` và `pop`; `pop` khi rỗng thì ném `NoSuchElementException`.
2. `indexBy(values, getKey)`: trả về `Map` tra theo khóa; hai phần tử trùng khóa thì báo lỗi.
3. `isSorted(items)`: danh sách đã tăng dần chưa? Kiểu cần giới hạn gì?

@@code YouDo.java

@@out YouDo.java

# Lỗi hay gặp

1. **Thêm sai kiểu** (`BrokenRawList.java`). Đây là lỗi *tốt*: bị chặn trước khi chạy.

@@out BrokenRawList.java

2. **Bỏ trống `< >`** (raw type). `List raw = names` tắt mọi kiểm tra. `Erasure.java`:

@@code Erasure.java

@@out Erasure.java

   Số 42 lọt vào, và lỗi chỉ nổ ở nơi **đọc**, có thể rất xa. Đừng dùng raw type, và đọc cảnh báo `unchecked` thay vì tắt nó.

3. **Hỏi kiểu lúc chạy.** Dòng đầu của `Erasure.java` in `true`: lúc chạy Java đã **xóa** tham số kiểu. Vì vậy không viết được `new T()`, `item instanceof T`, hay `T[]` trực tiếp.
4. **Generic hóa mọi thứ.** Phương thức chỉ dùng với `Order` thì cứ viết `Order`. Thêm `<T>` khi thật sự có từ hai kiểu trở lên cần dùng.

# Tóm tắt

- Tham số kiểu giúp trình biên dịch kiểm tra, không phải ép kiểu.
- Phương thức generic khai báo `<T>` trước kiểu trả về.
- `T extends X` khi cần gọi phương thức của `X`.
- `List<Integer>` không phải là `List<Number>`; đọc thì `? extends`, ghi thì `? super`.
- Lúc chạy, tham số kiểu không còn.

Bài tiếp theo: `027-comparable-and-comparator`, dạy Java cách sắp xếp đối tượng của bạn.
=====QUIZ
# Quiz: Generics

Trả lời mà không mở lại bài.

1. `List<String>` hơn `List` (raw) ở điểm nào? Lỗi được phát hiện lúc nào trong mỗi trường hợp?
2. Viết chữ ký của phương thức `first` nhận một danh sách kiểu bất kỳ và trả về phần tử đầu.
3. Vì sao `static <T> T max(List<T> a)` không gọi được `compareTo`? Sửa chữ ký.
4. `List<Dog>` có truyền được vào tham số `List<Animal>` không? Đổi tham số thế nào để chỉ **đọc**?
5. Phương thức `copyInto(target)` cần thêm các `Integer` vào `target`. Kiểu của `target` nên là gì?
6. Tìm lỗi: `class Cache<T> { T create() { return new T(); } }`.
7. Đoán kết quả: `new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass()`.
8. Khi nào **không** nên viết generic?

<details><summary>Đáp án gợi ý</summary>

1. Trình biên dịch chặn sai kiểu ngay. Raw type chỉ lộ lỗi lúc chạy, ở nơi đọc ra.
2. `static <T> T first(List<T> items)`.
3. `T` có thể là kiểu không biết so sánh. `static <T extends Comparable<T>> T max(List<T> a)`.
4. Không. `List<? extends Animal>`.
5. `Collection<? super Integer>`.
6. Lúc chạy không còn biết `T` là gì. Truyền vào một `Supplier<T>`.
7. `true`: kiểu tham số đã bị xóa.
8. Khi chỉ có một kiểu cụ thể dùng tới nó.

</details>
