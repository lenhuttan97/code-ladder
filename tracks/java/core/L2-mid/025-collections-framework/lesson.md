---
title: "Collections Framework: chọn đúng hộp đựng"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L1-junior/018-arraylist
  - tracks/java/core/L1-junior/019-hashmap
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/java-collections-framework-reference-guide/
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/package-summary.html#CollectionsFramework
video:
  youtube: null
  tiktok: null
---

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

```java
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Queue;
import java.util.Set;

public class Demo {
    public static void main(String[] args) {
        List<String> playlist = new ArrayList<>(List.of("Mưa", "Nắng", "Mưa"));
        System.out.println("List  " + playlist + " phần tử 1: " + playlist.get(1));

        Set<String> artists = new HashSet<>(playlist);
        System.out.println("Set   có " + artists.size() + " tên khác nhau, có Mưa: " + artists.contains("Mưa"));

        Queue<String> waiting = new ArrayDeque<>(List.of("Lan", "Minh"));
        waiting.offer("Hoa");
        System.out.println("Queue phục vụ " + waiting.poll() + ", còn " + waiting);

        Map<String, Integer> stock = new HashMap<>(Map.of("trà", 5));
        stock.merge("trà", -1, Integer::sum);
        System.out.println("Map   trà còn " + stock.get("trà") + ", kẹo: " + stock.getOrDefault("kẹo", 0));
    }
}
```

Kết quả của `Demo.java`:

```
List  [Mưa, Nắng, Mưa] phần tử 1: Nắng
Set   có 2 tên khác nhau, có Mưa: true
Queue phục vụ Lan, còn [Minh, Hoa]
Map   trà còn 4, kẹo: 0
```

- `poll()` trả về `null` khi hàng rỗng; `remove()` thì ném lỗi.
- `merge("trà", -1, Integer::sum)`: có sẵn thì cộng, chưa có thì đặt giá trị này.
- `getOrDefault` tránh `null` khi khóa không có.

### Thứ tự

```java
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.TreeMap;
import java.util.TreeSet;

public class Ordering {
    public static void main(String[] args) {
        List<Integer> numbers = List.of(300, 7, 42, 7, 100);
        System.out.println("HashSet có đủ: " + new HashSet<>(numbers).containsAll(numbers));
        System.out.println("LinkedHashSet: " + new LinkedHashSet<>(numbers));
        System.out.println("TreeSet:       " + new TreeSet<>(numbers));

        TreeMap<Integer, String> grades = new TreeMap<>();
        grades.put(0, "Yếu");
        grades.put(5, "Trung bình");
        grades.put(8, "Giỏi");
        System.out.println("7 điểm: " + grades.floorEntry(7).getValue());
    }
}
```

Kết quả của `Ordering.java`:

```
HashSet có đủ: true
LinkedHashSet: [300, 7, 42, 100]
TreeSet:       [7, 42, 100, 300]
7 điểm: Trung bình
```

`HashSet` không hứa gì về thứ tự in, nên ví dụ không in nó ra. `TreeMap.floorEntry(7)` tìm khóa lớn nhất không vượt quá 7: rất gọn cho bảng xếp loại, bậc thuế, khung giá.

### Bản không sửa được

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Immutable {
    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("a"));
        List<String> view = Collections.unmodifiableList(source);
        List<String> copy = List.copyOf(source);
        source.add("b");
        System.out.println("view " + view + ", copy " + copy);
        try {
            copy.add("c");
        } catch (UnsupportedOperationException error) {
            System.out.println("copy không cho sửa: " + error.getClass().getSimpleName());
        }
    }
}
```

Kết quả của `Immutable.java`:

```
view [a, b], copy [a]
copy không cho sửa: UnsupportedOperationException
```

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

```java
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class WeDo {
    static String firstRepeated(List<String> names) {
        Set<String> seen = new HashSet<>();
        for (String name : names) {
            if (!seen.add(name)) {
                return name;
            }
        }
        return null;
    }

    public static void main(String[] args) {
        System.out.println(firstRepeated(List.of("Lan", "Minh", "Hoa", "Minh", "Lan")));
        System.out.println(firstRepeated(List.of("Lan")));
    }
}
```

```
Minh
null
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `groupByLength(words)`: gom từ theo độ dài, độ dài ngắn đứng trước. Gợi ý: `computeIfAbsent`.
2. `History(capacity)`: nhớ các trang vừa xem, mới nhất trước; xem lại trang cũ thì đưa nó lên đầu; quá số lượng thì bỏ trang cũ nhất.
3. Chọn lớp cho: danh bạ in theo thứ tự chữ cái; các mã đơn đã xử lý; giỏ hàng cần hiện đúng thứ tự thêm vào.

```java
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class YouDo {
    /** Exercise 1: words grouped by length, shortest first. */
    static Map<Integer, List<String>> groupByLength(List<String> words) {
        Map<Integer, List<String>> groups = new TreeMap<>();
        for (String word : words) {
            groups.computeIfAbsent(word.length(), length -> new ArrayList<>()).add(word);
        }
        return groups;
    }

    /** Exercise 2: remember only the latest pages, newest first. */
    static class History {
        private final int capacity;
        private final Deque<String> pages = new ArrayDeque<>();

        History(int capacity) {
            this.capacity = capacity;
        }

        void visit(String page) {
            pages.remove(page);
            pages.addFirst(page);
            if (pages.size() > capacity) {
                pages.removeLast();
            }
        }

        List<String> latest() {
            return List.copyOf(pages);
        }
    }

    public static void main(String[] args) {
        System.out.println(groupByLength(List.of("trà", "bánh", "sữa", "mì")));
        History history = new History(2);
        for (String page : List.of("home", "cart", "home", "pay")) {
            history.visit(page);
        }
        System.out.println(history.latest());
    }
}
```

```
{2=[mì], 3=[trà, sữa], 4=[bánh]}
[pay, home]
```

Đáp án bài 3: `TreeMap`; `HashSet`; `ArrayList` hoặc `LinkedHashMap` (nếu cần tra theo sản phẩm).

# Lỗi hay gặp

```java
import java.util.ArrayList;
import java.util.ConcurrentModificationException;
import java.util.List;
import java.util.PriorityQueue;

public class Misconceptions {
    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>(List.of(4, 9, 3, 8));
        try {
            for (Integer score : scores) {
                if (score < 5) {
                    scores.remove(score);
                }
            }
        } catch (ConcurrentModificationException error) {
            System.out.println("xóa trong for-each: " + error.getClass().getSimpleName());
        }
        List<Integer> passed = new ArrayList<>(List.of(4, 9, 3, 8));
        passed.removeIf(score -> score < 5);
        System.out.println("removeIf: " + passed);

        List<Integer> numbers = new ArrayList<>(List.of(10, 20, 30));
        numbers.remove(1);
        numbers.remove(Integer.valueOf(10));
        System.out.println("remove theo vị trí rồi theo giá trị: " + numbers);

        PriorityQueue<Integer> queue = new PriorityQueue<>(List.of(1, 5, 2, 9, 3));
        System.out.println("in thẳng PriorityQueue: " + queue + ", lấy ra: " + queue.poll() + " " + queue.poll());
    }
}
```

Kết quả của `Misconceptions.java`:

```
xóa trong for-each: ConcurrentModificationException
removeIf: [9, 8]
remove theo vị trí rồi theo giá trị: [30]
in thẳng PriorityQueue: [1, 3, 2, 9, 5], lấy ra: 1 2
```

1. **Xóa trong lúc for-each.** Dùng `removeIf`, hoặc `Iterator.remove()`.
2. **Nhầm `remove(int)` với `remove(Object)`.** Trên `List<Integer>`, `remove(1)` xóa theo **vị trí**. Muốn xóa theo giá trị thì viết `Integer.valueOf(1)`.
3. **Tưởng `PriorityQueue` in ra đã sắp xếp.** Chỉ `poll()` mới lấy đúng thứ tự.
4. **Dùng kiểu nguyên thủy làm tham số kiểu** (`BrokenAsList.java`):

```
BrokenAsList.java:5: error: unexpected type
        List<int> numbers = List.of(1, 2);
             ^
  required: reference
  found:    int
1 error
error: compilation failed
```

   Collection chỉ chứa đối tượng. Viết `List<Integer>`; Java tự chuyển qua lại với `int`.

5. **Thiếu `equals` và `hashCode`** cho lớp của mình rồi bỏ vào `HashSet`. Hai đối tượng cùng nội dung bị coi là khác nhau (bài 019). `record` ở bài 030 giải quyết sẵn.

# Tóm tắt

- `List` theo vị trí, `Set` không trùng, `Queue` theo lượt, `Map` theo khóa.
- `Hash` nhanh, `Linked` giữ thứ tự thêm, `Tree` luôn sắp xếp.
- Khai báo biến bằng interface.
- `List.copyOf` cho bản sao không sửa được.
- Không sửa collection trong for-each; dùng `removeIf`.

Bài tiếp theo: `026-generics`, ý nghĩa của phần trong dấu `< >`.
