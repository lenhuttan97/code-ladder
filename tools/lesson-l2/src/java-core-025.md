title: Collections Framework: chọn đúng hộp đựng
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/package-summary.html#CollectionsFramework

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn `List`, `Set`, `Queue` hay `Map` từ câu hỏi mà chương trình cần trả lời.
2. Chọn lớp cài đặt (`ArrayList`, `HashSet`, `TreeMap`, ...) theo thứ tự và tốc độ cần có.
3. Khai báo biến bằng interface, và giải thích lợi ích.
4. Tránh lỗi sửa collection trong lúc đang lặp.

# Giải thích

Bạn đã dùng `ArrayList` (018) và `HashMap` (019). Đó là hai trong nhiều hộp đựng của Java. **Collections Framework** xếp chúng theo hai tầng: **interface** nói hộp *làm được gì*, lớp cài đặt nói nó *làm thế nào*.

## Bước 1: chọn interface theo câu hỏi

| Câu hỏi chính | Interface |
|---|---|
| Phần tử thứ `i` là gì? Có thứ tự, cho trùng | `List` |
| Đã có chưa? Không cho trùng | `Set` |
| Ai tới lượt tiếp theo? | `Queue`, `Deque` |
| Với khóa này thì giá trị là gì? | `Map` |

`Map` không kế thừa `Collection`, vì nó chứa **cặp** chứ không chứa từng phần tử.

## Bước 2: chọn lớp cài đặt

| Cần | `Set` | `Map` |
|---|---|---|
| nhanh nhất, không cần thứ tự | `HashSet` | `HashMap` |
| giữ thứ tự thêm vào | `LinkedHashSet` | `LinkedHashMap` |
| luôn sắp xếp | `TreeSet` | `TreeMap` |

Với `List`, dùng `ArrayList`. Với `Queue` và `Deque`, dùng `ArrayDeque`; cần lấy phần tử nhỏ nhất trước thì dùng `PriorityQueue`.

Các lớp `Hash...` tra cứu trung bình O(1); các lớp `Tree...` là O(log n), đổi lại luôn có thứ tự.

## Khai báo bằng interface

```java
List<String> names = new ArrayList<>();
```

Phần còn lại của chương trình chỉ biết `List`. Sau này đổi `ArrayList` thành loại khác chỉ phải sửa một chỗ. Đây là ý của bài 021 áp dụng cho thư viện chuẩn.

# Ví dụ

## Ví dụ mẫu (I Do)

### Bốn loại, bốn câu hỏi

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

- `poll()` trả về `null` khi hàng rỗng; `remove()` thì ném lỗi.
- `merge("trà", -1, Integer::sum)`: có sẵn thì cộng, chưa có thì đặt giá trị này.
- `getOrDefault` tránh `null` khi khóa không có.

### Thứ tự

@@code Ordering.java

Kết quả của `Ordering.java`:

@@out Ordering.java

`HashSet` không hứa gì về thứ tự in, nên ví dụ không in nó ra. `TreeMap.floorEntry(7)` tìm khóa lớn nhất không vượt quá 7: rất gọn cho bảng xếp loại, bậc thuế, khung giá.

### Bản không sửa được

@@code Immutable.java

Kết quả của `Immutable.java`:

@@out Immutable.java

`unmodifiableList` là **cửa sổ** nhìn vào danh sách gốc: gốc đổi thì nó đổi. `List.copyOf` là bản sao độc lập. Cả hai đều từ chối việc sửa.

## Cùng làm (We Do): tên đầu tiên bị lặp

`Set.add` trả về `false` khi phần tử đã có. Dùng điều đó:

```java
static String firstRepeated(List<String> names) {
    Set<String> seen = new ____<>();
    for (String name : names) {
        if (____) {
            return name;
        }
    }
    return null;
}
```

Gợi ý: ở đây có cần thứ tự không? Một lệnh vừa kiểm tra vừa thêm được không?

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `groupByLength(words)`: gom từ theo độ dài, độ dài ngắn đứng trước. Gợi ý: `computeIfAbsent`.
2. `History(capacity)`: nhớ các trang vừa xem, mới nhất trước; xem lại trang cũ thì đưa nó lên đầu; quá số lượng thì bỏ trang cũ nhất.
3. Chọn lớp cho: danh bạ in theo thứ tự chữ cái; các mã đơn đã xử lý; giỏ hàng cần hiện đúng thứ tự thêm vào.

@@code YouDo.java

@@out YouDo.java

Đáp án bài 3: `TreeMap`; `HashSet`; `ArrayList` hoặc `LinkedHashMap` (nếu cần tra theo sản phẩm).

# Lỗi hay gặp

@@code Misconceptions.java

Kết quả của `Misconceptions.java`:

@@out Misconceptions.java

1. **Xóa trong lúc for-each.** Dùng `removeIf`, hoặc `Iterator.remove()`.
2. **Nhầm `remove(int)` với `remove(Object)`.** Trên `List<Integer>`, `remove(1)` xóa theo **vị trí**. Muốn xóa theo giá trị thì viết `Integer.valueOf(1)`.
3. **Tưởng `PriorityQueue` in ra đã sắp xếp.** Chỉ `poll()` mới lấy đúng thứ tự.
4. **Dùng kiểu nguyên thủy làm tham số kiểu** (`BrokenAsList.java`):

@@out BrokenAsList.java

   Collection chỉ chứa đối tượng. Viết `List<Integer>`; Java tự chuyển qua lại với `int`.

5. **Thiếu `equals` và `hashCode`** cho lớp của mình rồi bỏ vào `HashSet`. Hai đối tượng cùng nội dung bị coi là khác nhau (bài 019). `record` ở bài 030 giải quyết sẵn.

# Tóm tắt

- `List` theo vị trí, `Set` không trùng, `Queue` theo lượt, `Map` theo khóa.
- `Hash` nhanh, `Linked` giữ thứ tự thêm, `Tree` luôn sắp xếp.
- Khai báo biến bằng interface.
- `List.copyOf` cho bản sao không sửa được.
- Không sửa collection trong for-each; dùng `removeIf`.

Bài tiếp theo: `026-generics`, ý nghĩa của phần trong dấu `< >`.
=====QUIZ
# Quiz: Collections Framework

Trả lời mà không mở lại bài.

1. Chọn interface: (a) các email đã đăng ký; (b) hàng khách chờ thanh toán; (c) giá theo mã sản phẩm; (d) các bước nấu ăn.
2. `HashMap`, `LinkedHashMap`, `TreeMap` khác nhau ở điểm nào?
3. Vì sao nên viết `List<String> a = new ArrayList<>()` thay vì `ArrayList<String> a = ...`?
4. Đoán kết quả: `new TreeSet<>(List.of("c", "a", "b", "a"))`.
5. `List<Integer> n = [5, 6, 7]`. `n.remove(1)` để lại gì? Làm sao xóa **số** 7?
6. Đoạn sau có thể ném lỗi gì? Viết lại.

   ```java
   for (String s : names) {
       if (s.isBlank()) names.remove(s);
   }
   ```

7. `Collections.unmodifiableList(a)` và `List.copyOf(a)`: sau khi `a.add("x")`, cái nào có `"x"`?
8. Điểm từ 0 tới 10 đổi sang xếp loại theo mốc 0, 5, 8. `TreeMap` giúp gì?

<details><summary>Đáp án gợi ý</summary>

1. (a) `Set`; (b) `Queue`; (c) `Map`; (d) `List`.
2. Không có thứ tự; thứ tự thêm vào; sắp theo khóa.
3. Đổi lớp cài đặt chỉ sửa một chỗ, và code không vô tình phụ thuộc vào chi tiết của `ArrayList`.
4. `[a, b, c]`.
5. `[5, 7]`. `n.remove(Integer.valueOf(7))`.
6. `ConcurrentModificationException`. `names.removeIf(String::isBlank)`.
7. `unmodifiableList`, vì nó chỉ là cửa sổ nhìn vào `a`.
8. `floorEntry(điểm)` trả về ngay mốc phù hợp, không cần chuỗi `if`.

</details>
