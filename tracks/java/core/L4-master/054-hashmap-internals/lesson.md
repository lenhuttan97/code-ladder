---
title: ""Bên trong HashMap: bucket, va chạm và resize""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L1-junior/019-hashmap
  - tracks/java/core/L4-master/052-jvm-architecture
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/how-java-hashmaps-work-internal-mechanics-explained/
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html
  - https://github.com/openjdk/jdk/blob/jdk-21%2B35/src/java.base/share/classes/java/util/HashMap.java  # spread, load factor, trees
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tính bucket của một khóa từ mã băm và số bucket.
2. Giải thích vì sao tra cứu trung bình O(1), và khi nào không còn đúng.
3. Mô tả resize và chọn kích thước ban đầu.
4. Sửa ba lỗi khóa: thiếu `hashCode`, khóa đổi được, mã băm kém.

# Giải thích

Bài 019 dùng `HashMap` như hộp đen. Giờ ta tự viết phần lõi của nó, đủ nhỏ để đọc hết trong mười phút.

## Từ khóa tới bucket

`HashMap` là một mảng các **bucket**. Để tìm chỗ cho khóa:

1. Gọi `hashCode()`.
2. Trộn nửa cao vào nửa thấp: `hash ^ (hash >>> 16)`. Bước sau chỉ dùng vài bit thấp, trộn để bit cao cũng có tiếng nói.
3. Lấy `hash & (số bucket - 1)`. Số bucket luôn là lũy thừa của 2 nên phép này bằng với chia lấy dư, và nhanh hơn.

## Va chạm

Hai khóa vào cùng bucket gọi là **va chạm**. Bucket giữ một chuỗi các mục; tìm thì đi dọc chuỗi, so mã băm trước rồi mới gọi `equals`.

`HashMap` thật còn đổi chuỗi quá dài (từ 8 mục, khi bảng đã có ít nhất 64 bucket) thành cây đỏ đen, để trường hợp xấu là O(log n) thay vì O(n).

## Resize

Số mục vượt **load factor** × số bucket (mặc định 0,75) thì mảng tăng gấp đôi và mọi mục được xếp lại.

# Ví dụ

## Ví dụ mẫu (I Do): phần lõi trong một class

`SimpleHashMap.java`:

```java
import java.util.Objects;

/** The core of a hash map: an array of buckets, each holding a linked list of entries. */
public class SimpleHashMap<K, V> {
    private static final class Node<K, V> {
        final K key;
        final int hash;
        V value;
        Node<K, V> next;

        Node(K key, int hash, V value, Node<K, V> next) {
            this.key = key;
            this.hash = hash;
            this.value = value;
            this.next = next;
        }
    }

    private Node<K, V>[] table = newTable(16);
    private int size;

    @SuppressWarnings("unchecked")
    private static <K, V> Node<K, V>[] newTable(int length) {
        return (Node<K, V>[]) new Node<?, ?>[length];
    }

    static int spread(Object key) {
        int hash = Objects.hashCode(key);
        return hash ^ (hash >>> 16);
    }

    public V get(K key) {
        Node<K, V> node = find(key, spread(key));
        return node == null ? null : node.value;
    }

    public void put(K key, V value) {
        int hash = spread(key);
        Node<K, V> node = find(key, hash);
        if (node != null) {
            node.value = value;
            return;
        }
        if (size + 1 > table.length * 3 / 4) {
            resize();
        }
        int bucket = hash & (table.length - 1);
        table[bucket] = new Node<>(key, hash, value, table[bucket]);
        size++;
    }

    private Node<K, V> find(K key, int hash) {
        for (Node<K, V> node = table[hash & (table.length - 1)]; node != null; node = node.next) {
            if (node.hash == hash && Objects.equals(node.key, key)) {
                return node;
            }
        }
        return null;
    }

    private void resize() {
        Node<K, V>[] old = table;
        table = newTable(old.length * 2);
        for (Node<K, V> head : old) {
            for (Node<K, V> node = head; node != null; node = node.next) {
                int bucket = node.hash & (table.length - 1);
                table[bucket] = new Node<>(node.key, node.hash, node.value, table[bucket]);
            }
        }
    }

    public int size() {
        return size;
    }

    int buckets() {
        return table.length;
    }

    int longestChain() {
        int longest = 0;
        for (Node<K, V> head : table) {
            int length = 0;
            for (Node<K, V> node = head; node != null; node = node.next) {
                length++;
            }
            longest = Math.max(longest, length);
        }
        return longest;
    }
}
```

Các quyết định:

1. `find` dùng chung cho `get` và `put`, nên quy tắc so khóa chỉ nằm ở một chỗ.
2. So `node.hash == hash` trước: so hai số nguyên rẻ hơn gọi `equals`.
3. Giữ `hash` trong mục để resize không phải gọi lại `hashCode`.
4. Kiểm tra khóa đã có **trước** khi resize, để ghi đè không làm bảng phình.

`Demo.java`:

```java
public class Demo {
    public static void main(String[] args) {
        for (String key : new String[] {"tea", "milk", "Aa", "BB"}) {
            int hash = SimpleHashMap.spread(key);
            System.out.printf("%-4s hash %8d bucket %2d of 16, %2d of 32%n", key, hash, hash & 15, hash & 31);
        }

        SimpleHashMap<Integer, String> orders = new SimpleHashMap<>();
        for (int id = 1; id <= 13; id++) {
            orders.put(id, "order " + id);
            if (id >= 12) {
                System.out.println(orders.size() + " entries, " + orders.buckets() + " buckets");
            }
        }
        System.out.println(orders.get(7) + ", " + orders.get(99));
    }
}
```

```
tea  hash   114705 bucket  1 of 16, 17 of 32
milk hash  3351592 bucket  8 of 16,  8 of 32
Aa   hash     2112 bucket  0 of 16,  0 of 32
BB   hash     2112 bucket  0 of 16,  0 of 32
12 entries, 16 buckets
13 entries, 32 buckets
order 7, null
```

- `"Aa"` và `"BB"` có cùng `hashCode` là 2112. Đó là va chạm thật, hai chuỗi khác nhau.
- Mục thứ 13 vượt mức 12 (0,75 × 16), bảng tăng lên 32.
- `tea` chuyển từ bucket 1 sang 17, `milk` ở nguyên bucket 8. Khi bảng gấp đôi, mỗi mục hoặc ở yên hoặc dời đúng 16 ô, vì phép `&` chỉ nhìn thêm một bit.

## Mã băm kém thì O(1) biến mất

`BadHash.java`:

```java
public class BadHash {
    static int comparisons;

    record GoodKey(int id) {
        @Override
        public boolean equals(Object other) {
            comparisons++;
            return other instanceof GoodKey key && key.id == id;
        }

        @Override
        public int hashCode() {
            return Integer.hashCode(id);
        }
    }

    record ConstantKey(int id) {
        @Override
        public boolean equals(Object other) {
            comparisons++;
            return other instanceof ConstantKey key && key.id == id;
        }

        @Override
        public int hashCode() {
            return 42;
        }
    }

    public static void main(String[] args) {
        SimpleHashMap<GoodKey, Integer> good = new SimpleHashMap<>();
        SimpleHashMap<ConstantKey, Integer> bad = new SimpleHashMap<>();
        for (int id = 0; id < 1_000; id++) {
            good.put(new GoodKey(id), id);
            bad.put(new ConstantKey(id), id);
        }
        System.out.println("longest chain: good " + good.longestChain() + ", constant " + bad.longestChain());

        comparisons = 0;
        good.get(new GoodKey(0));
        System.out.println("comparisons, good hash: " + comparisons);
        comparisons = 0;
        bad.get(new ConstantKey(0));
        System.out.println("comparisons, constant hash: " + comparisons);
    }
}
```

```
longest chain: good 1, constant 1000
comparisons, good hash: 1
comparisons, constant hash: 485
```

`hashCode` luôn trả 42 là **hợp lệ** theo quy định, và biến map thành danh sách liên kết. Chương trình vẫn đúng, chỉ chậm dần khi dữ liệu lớn lên.

## Cùng làm (We Do): khóa biến mất

`MutableKey.java`:

```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class MutableKey {
    public static void main(String[] args) {
        List<String> key = new ArrayList<>(List.of("tea"));
        Map<List<String>, Integer> prices = new HashMap<>();
        prices.put(key, 10);

        key.add("milk");
        System.out.println("get:         " + prices.get(key));
        System.out.println("containsKey: " + prices.containsKey(key));
        System.out.println("size:        " + prices.size());
        System.out.println("printed:     " + prices);
    }
}
```

Điền dự đoán cho bốn dòng, rồi giải thích dòng thứ tư:

```
get: ____   containsKey: ____   size: ____   printed: ____
```

```
get:         null
containsKey: false
size:        1
printed:     {[tea, milk]=10}
```

Đáp án: mục vẫn nằm trong map, ở bucket tính từ mã băm **cũ**. Tra bằng khóa đã đổi thì tìm ở bucket khác. Mục đó không lấy ra được, không xóa được bằng khóa, và map giữ nó mãi: vừa sai vừa rò rỉ. Dùng khóa bất biến: `String`, số, `record` chỉ chứa giá trị bất biến.

## Tự làm (You Do)

1. Bảng 64 bucket chứa tối đa bao nhiêu mục trước khi resize? Cần chứa 10 000 mục mà không resize thì cần bao nhiêu bucket?
2. Viết `remove(K key)` cho `SimpleHashMap`. Nhớ trường hợp mục cần xóa đứng đầu chuỗi. Thêm vào test so với `HashMap` thật.
3. Viết hai chuỗi 4 ký tự có cùng `hashCode`. Gợi ý: ghép từ `"Aa"` và `"BB"`.

Lời giải: (1) 48; 16 384, vì 8192 × 0,75 chỉ được 6144. Từ Java 19 viết `HashMap.newHashMap(10_000)` cho gọn. (3) `"AaAa"`, `"AaBB"`, `"BBAa"`, `"BBBB"` đều trùng nhau.

# Lỗi hay gặp

## 1. Có `equals` mà thiếu `hashCode`

`MissingHashCode.java`:

```java
import java.util.HashMap;
import java.util.Map;

@SuppressWarnings("overrides")
public class MissingHashCode {
    static class Seat {
        final int number;

        Seat(int number) {
            this.number = number;
        }

        @Override
        public boolean equals(Object other) {
            return other instanceof Seat seat && seat.number == number;
        }
    }

    record RecordSeat(int number) {}

    public static void main(String[] args) {
        Map<Object, String> guests = new HashMap<>();
        guests.put(new Seat(7), "Lan");
        guests.put(new RecordSeat(7), "Minh");
        System.out.println("equal: " + new Seat(7).equals(new Seat(7)));
        System.out.println("class without hashCode: " + guests.get(new Seat(7)));
        System.out.println("record: " + guests.get(new RecordSeat(7)));
    }
}
```

```
equal: true
class without hashCode: null
record: Minh
```

Vì sao: `hashCode` mặc định khác nhau giữa hai object, nên tra ở bucket khác trước khi kịp gọi `equals`. Sửa: viết cả hai, hoặc dùng `record`.

## 2. Dựa vào thứ tự duyệt của `HashMap`

Thứ tự theo bucket, và đổi khi resize. Test qua hôm nay, hỏng khi thêm một mục. Sửa: `LinkedHashMap` cho thứ tự thêm, `TreeMap` cho thứ tự khóa.

## 3. Nhiều thread cùng ghi vào một `HashMap`

Hai thread cùng resize có thể làm mất mục. Không có lỗi nào được ném ra. Sửa: `ConcurrentHashMap`, và dùng `merge` hoặc `computeIfAbsent` thay cho `get` rồi `put`.

## 4. "O(1) nên lúc nào cũng nhanh hơn"

Với vài phần tử, duyệt một mảng nhỏ có thể nhanh ngang. Và mỗi mục của `HashMap` là một object riêng, tốn bộ nhớ hơn mảng nhiều. Sửa: chọn theo thao tác cần làm, đo khi quan trọng.

# Tóm tắt

- Bucket = mã băm đã trộn `&` (số bucket − 1).
- Va chạm nối thành chuỗi; `HashMap` thật đổi chuỗi dài thành cây.
- Vượt 0,75 thì gấp đôi và xếp lại.
- `equals` và `hashCode` đi cùng nhau; khóa phải bất biến.
- O(1) là trung bình, với điều kiện mã băm rải đều.

Bài tiếp theo: `055-performance-profiling`, tìm xem chương trình chậm ở đâu.
