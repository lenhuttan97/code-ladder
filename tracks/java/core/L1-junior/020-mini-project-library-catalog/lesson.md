---
title: "Mini-project: catalog thư viện"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/016-inheritance
  - tracks/java/core/L1-junior/017-polymorphism
  - tracks/java/core/L1-junior/018-arraylist
  - tracks/java/core/L1-junior/019-hashmap
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html  # get, putIfAbsent
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayList.html  # danh sách kết quả
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chọn `ArrayList` hay `HashMap` dựa trên câu hỏi mà chương trình phải trả lời.
- Dùng một `HashMap` làm nơi lưu chính và suy ra các danh sách kết quả từ đó.
- Tính phí trễ theo từng loại tài liệu bằng đa hình.
- Giữ dữ liệu bên trong catalog không bị sửa từ ngoài.

# Giải thích

Bài này ghép các bài 016–019. Thư viện có sách và tạp chí. Cần: thêm tài liệu, tìm theo mã, tìm theo từ trong tên, mượn,
trả, tính phí trễ hạn.

## 1. Chọn chỗ chứa theo câu hỏi

| Câu hỏi | Cần gì | Dùng |
|---|---|---|
| Mã `B1` là cuốn nào? | tra theo khóa | `HashMap<String, Item>` |
| Những cuốn nào có chữ "Java"? | danh sách kết quả | `ArrayList<Item>` |
| Có trùng mã không? | khóa duy nhất | `HashMap` |

Nơi lưu chính là một map theo mã. Danh sách kết quả được tạo mới mỗi lần tìm. Nếu vừa giữ map vừa giữ thêm một danh sách tất
cả tài liệu, mỗi lần thêm xóa phải nhớ cập nhật cả hai, và sớm muộn cũng lệch.

Ta dùng `LinkedHashMap`, một loại `HashMap` nhớ thứ tự thêm vào, để in ra ổn định.

## 2. Chỗ nào dùng kế thừa

Sách và tạp chí đều có mã, tên, trạng thái mượn. Khác ở số ngày được mượn và phí trễ mỗi ngày. Phần chung vào `Item`; phần
khác thành phương thức ghi đè.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: các loại tài liệu

File `demo/Item.java`:

```java
public class Item {
    private final String id;
    private final String title;
    private boolean borrowed;

    public Item(String id, String title) {
        this.id = id;
        this.title = title;
    }

    public int loanDays() {
        return 14;
    }

    public int lateFeePerDay() {
        return 2_000;
    }

    public int lateFee(int daysKept) {
        int lateDays = Math.max(0, daysKept - loanDays());
        return lateDays * lateFeePerDay();
    }

    public boolean borrow() {
        if (borrowed) {
            return false;
        }
        borrowed = true;
        return true;
    }

    public void giveBack() {
        borrowed = false;
    }

    public String getId() {
        return id;
    }

    public String getTitle() {
        return title;
    }

    @Override
    public String toString() {
        return id + " " + title + (borrowed ? " (đang mượn)" : "");
    }
}
```

File `demo/Magazine.java`:

```java
public class Magazine extends Item {
    public Magazine(String id, String title) {
        super(id, title);
    }

    @Override
    public int loanDays() {
        return 3;
    }

    @Override
    public int lateFeePerDay() {
        return 1_000;
    }
}
```

Vì sao viết thế này?

- `lateFee` viết một lần ở `Item`. Nó gọi `loanDays()` và `lateFeePerDay()`, và đa hình chọn đúng số cho từng loại. `Magazine`
  không chép công thức.
- `Math.max(0, ...)` để trả sớm không bị phí âm.
- Trạng thái `borrowed` chỉ đổi qua `borrow()` và `giveBack()`.

## Bước 2: catalog

File `demo/Catalog.java`:

```java
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class Catalog {
    private final Map<String, Item> itemsById = new LinkedHashMap<>();

    public boolean add(Item item) {
        return itemsById.putIfAbsent(item.getId(), item) == null;
    }

    public Item find(String id) {
        return itemsById.get(id);
    }

    public List<Item> search(String text) {
        List<Item> found = new ArrayList<>();
        for (Item item : itemsById.values()) {
            if (item.getTitle().toLowerCase().contains(text.toLowerCase())) {
                found.add(item);
            }
        }
        return found;
    }

    public boolean borrow(String id) {
        Item item = find(id);
        return item != null && item.borrow();
    }

    public int size() {
        return itemsById.size();
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Catalog catalog = new Catalog();
        catalog.add(new Item("B1", "Java cơ bản"));
        catalog.add(new Item("B2", "SQL cơ bản"));
        catalog.add(new Magazine("M1", "Tạp chí Java"));
        System.out.println("Trùng mã: " + catalog.add(new Item("B1", "Cuốn khác")));

        System.out.println("Mượn B1: " + catalog.borrow("B1"));
        System.out.println("Mượn B1 lần nữa: " + catalog.borrow("B1"));
        System.out.println("Mượn X9: " + catalog.borrow("X9"));
        System.out.println(catalog.search("java"));

        System.out.println("Phí sách giữ 16 ngày: " + catalog.find("B1").lateFee(16));
        System.out.println("Phí tạp chí giữ 16 ngày: " + catalog.find("M1").lateFee(16));
    }
}
```

```text
Trùng mã: false
Mượn B1: true
Mượn B1 lần nữa: false
Mượn X9: false
[B1 Java cơ bản (đang mượn), M1 Tạp chí Java]
Phí sách giữ 16 ngày: 4000
Phí tạp chí giữ 16 ngày: 13000
```

Vì sao viết thế này?

- `putIfAbsent` chỉ thêm khi mã chưa có, và trả về `null` khi thêm được. Dùng `put` thì cuốn cũ bị ghi đè im lặng.
- `find` trả về `null` khi không có mã. `borrow` kiểm tra `item != null` trước; `&&` dừng ngay nên không gọi phương thức trên
  `null`.
- `Catalog` làm việc với `Item`, không hề nhắc tới `Magazine`. Thêm loại DVD không phải sửa lớp này.
- Tính tay để kiểm: sách trễ 16 − 14 = 2 ngày × 2000; tạp chí trễ 16 − 3 = 13 ngày × 1000.

## Cùng làm (We Do): thống kê theo tác giả

Yêu cầu: đếm số sách của mỗi tác giả từ một danh sách sách, in theo tên tác giả.

Điền các chỗ trống. Gợi ý: ta hỏi "tác giả này có mấy cuốn?", vậy key là gì?

```java
static Map<String, Integer> countByAuthor(List<Book> books) {
    Map<____, ____> counts = new TreeMap<>();
    for (Book book : books) {
        counts.merge(____, 1, ____);
    }
    return counts;
}
```

Đáp án, file `weDo/Main.java`:

```java
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        List<Book> books = List.of(
            new Book("Java cơ bản", "Lan"),
            new Book("Git cơ bản", "Minh"),
            new Book("Java nâng cao", "Lan"));
        System.out.println(countByAuthor(books));
    }

    static Map<String, Integer> countByAuthor(List<Book> books) {
        Map<String, Integer> counts = new TreeMap<>();
        for (Book book : books) {
            counts.merge(book.author(), 1, Integer::sum);
        }
        return counts;
    }
}

record Book(String title, String author) {
}
```

```text
{Lan=2, Minh=1}
```

`record` (gặp ở bài 019) hợp cho dữ liệu chỉ để đọc: Java tự tạo constructor, `title()`, `author()`, `toString()`.

## Tự làm (You Do)

1. **`youDo1/`** — thêm lớp `Dvd` kế thừa `Item`: mượn 7 ngày, phí 5000 mỗi ngày. In phí khi giữ 10 ngày. Kết quả: `15000`.
2. **`youDo2/`** — viết `static List<Item> sortedByTitle(List<Item> items)` trả về danh sách mới xếp theo tên, danh sách gốc
   không đổi. Với `B2 SQL`, `B1 Java`. In cả hai. Kết quả: `[B1 Java, B2 SQL]`, `[B2 SQL, B1 Java]`.
3. **`youDo3/`** — ghi lại ai đang mượn cuốn nào bằng `Map<String, String>` (mã → tên người). Viết lớp `LoanDesk` có
   `lend(id, person)` (đã có người mượn thì `false`), `giveBack(id)`, `borrowerOf(id)` trả về `"chưa ai mượn"` nếu trống. Cho
   Lan mượn B1, Minh mượn B1, trả B1. In kết quả lần hai, người mượn trước và sau khi trả. Kết quả: `false`, `Lan`,
   `chưa ai mượn`.

# Lỗi hay gặp

## 1. `put` ghi đè mà không biết

Đoạn này chạy nhưng mất dữ liệu, file `wrongOverwrite/Main.java`:

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<String, String> titles = new HashMap<>();
        titles.put("B1", "Java cơ bản");
        titles.put("B1", "Cuốn khác");
        System.out.println(titles);
    }
}
```

```text
{B1=Cuốn khác}
```

Vì sao: key đã có thì `put` thay value cũ. Cách sửa: `putIfAbsent`, và kiểm tra giá trị trả về.

## 2. Quên trường hợp không tìm thấy

Sai, file `brokenNotFound/Main.java`:

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<String, String> titles = new HashMap<>();
        titles.put("B1", "Java cơ bản");
        String title = titles.get("X9");
        System.out.println(title.toUpperCase());
    }
}
```

```text
java.lang.NullPointerException: Cannot invoke "String.toUpperCase()"
```

Vì sao: `get` trả về `null` khi không có key, lỗi nổ ở dòng sau. Cách sửa: kiểm tra `null` ngay sau `get`, hoặc
`getOrDefault`.

## 3. Trả thẳng danh sách bên trong ra ngoài

Đoạn này chạy nhưng bên ngoài xóa được dữ liệu, file `wrongLeak/Main.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Shelf shelf = new Shelf();
        shelf.getTitles().clear();
        System.out.println(shelf.getTitles().size());
    }
}

class Shelf {
    private final List<String> titles = new ArrayList<>(List.of("Java", "SQL"));

    List<String> getTitles() {
        return titles;
    }
}
```

```text
0
```

Vì sao: getter đưa ra chính danh sách bên trong (giống mảng ở bài 014). Cách sửa: `return List.copyOf(titles);`, bản sao này
không sửa được.

# Tóm tắt

- Tra theo khóa thì `HashMap`; kết quả nhiều phần tử thì `ArrayList`.
- Một nơi lưu chính, mọi danh sách khác suy ra từ nó.
- Công thức chung ở lớp cha gọi các phương thức mà lớp con ghi đè.
- `putIfAbsent` chống ghi đè; `List.copyOf` chống sửa từ ngoài.

Bài tiếp theo: `021-interfaces-and-abstract-classes` — cam kết về hành vi mà không cần chung lớp cha.
