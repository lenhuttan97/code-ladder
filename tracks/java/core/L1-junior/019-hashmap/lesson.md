---
title: "HashMap: lưu cặp key-value và chọn key đúng"
track: java/core       # <group>/<track>, see the track table in AGENTS.md
level: L1              # L0 | L1 | L2 | L3 | L4
prereqs: [tracks/java/core/L1-junior/018-arraylist]            # lesson paths this one builds on
status: verified          # draft | verified | scripted | recorded | published
scene3d: null          # folder in video-engine/clips/three/, only when 3D helps
sources:               # URLs used
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html
  - https://docs.python.org/3/library/stdtypes.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map
  - https://www.freecodecamp.org/news/the-java-handbook/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Lưu, đọc, xoá, duyệt các cặp key-value bằng `HashMap`.
- Nói được key là duy nhất, và `put` với key đã có thì ghi đè.
- Biết vì sao key tự định nghĩa phải có `equals` và `hashCode` (hoặc dùng `record`).
- So sánh được `HashMap` với `dict` của Python và `Map` của JavaScript.

# Giải thích

`HashMap<K, V>` lưu các cặp **key → value**. Cho key, lấy value ra ngay, không
cần duyệt từ đầu như `ArrayList`. Giống như là danh bạ điện thoại: tìm theo
tên, không tìm theo số thứ tự.

```java
Map<String, Integer> age = new HashMap<>();
age.put("An", 20);                       // thêm
age.get("An");                           // 20
age.getOrDefault("Binh", 0);             // 0, vì chưa có key "Binh"
age.containsKey("An");                   // true
age.remove("An");                        // xoá, trả về value cũ
for (Map.Entry<String, Integer> e : age.entrySet()) {   // duyệt
    System.out.println(e.getKey() + "=" + e.getValue());
}
```

Các quy tắc cần nhớ:

- **Key là duy nhất.** `put` với key đã có thì ghi đè value và trả về value cũ
  (key mới thì trả về `null`).
- **`get` key không có thì trả về `null`.** Muốn có giá trị mặc định thì dùng
  `getOrDefault`.
- **Cho phép một key `null`**, và nhiều value `null`.
- **Không đảm bảo thứ tự.** Cần nhớ thứ tự thêm vào thì dùng `LinkedHashMap`;
  cần key luôn được sắp xếp thì dùng `TreeMap`.

## Bên trong, nói ngắn

`HashMap` gọi `key.hashCode()` để chọn một "ngăn" (bucket). Trong ngăn đó, nó
dùng `key.equals(...)` để tìm đúng key. Vì vậy tìm, thêm, xoá đều trung bình
O(1), tức là không chậm đi khi map lớn. Hợp đồng của Java: **hai object
`equals` nhau thì phải có cùng `hashCode`**. Chi tiết nằm ở bài
`hashmap-internals`.

# Ví dụ

Đếm số lần mỗi từ xuất hiện trong một câu, bằng `merge`:

```java
Map<String, Integer> counts = new TreeMap<>();   // TreeMap để in theo thứ tự chữ cái
for (String word : "the cat and the dog and the bird".split(" ")) {
    counts.merge(word, 1, Integer::sum);          // chưa có thì đặt 1, có rồi thì cộng 1
}
```

Cách tương đương, dễ đọc hơn với người mới: `counts.put(word, counts.getOrDefault(word, 0) + 1)`.

Kết quả chạy thật (JDK 21.0.13.1):

```
and=2
bird=1
cat=1
dog=1
the=3
```

Chạy cả ví dụ: `bash code/run.sh`.

# Lỗi hay gặp

## 1. Key tự định nghĩa mà thiếu `equals` / `hashCode`

```java
static class Point {
    final int x, y;
    Point(int x, int y) { this.x = x; this.y = y; }
}

map.put(new Point(1, 2), "A");
System.out.println(map.get(new Point(1, 2)));
```

Kết quả chạy thật:

```
get(new Point(1, 2)) = null
```

Hai `Point(1, 2)` trông giống nhau nhưng là hai object khác nhau. Không có
`equals`/`hashCode`, Java so sánh theo địa chỉ, nên map không thấy key.

Cách sửa gọn nhất: dùng `record`, Java tự sinh `equals` và `hashCode` theo các
trường:

```java
record Point(int x, int y) {}
```

Kết quả chạy thật:

```
get(new Point(1, 2)) = A
```

(Dùng `class` thường thì tự viết `equals` và `hashCode`, và phải viết cả hai.)

## 2. Sửa key sau khi đã `put`

Key là `List` rồi `add` thêm phần tử: `hashCode` đổi, map tìm sai ngăn.

```
sau khi sua key = null
```

Quy tắc: dùng key **không đổi** (`String`, `Integer`, `record`).

# So sánh: HashMap vs dict vs Map

| | Java `HashMap` | Python `dict` | JavaScript `Map` |
|---|---|---|---|
| Key `null`/`None` | một key `null` | `None` làm key được | `null` làm key được |
| Key không có | `get` trả `null` | `d[k]` báo `KeyError`; `d.get(k)` trả `None` | `get` trả `undefined` |
| Thứ tự duyệt | không đảm bảo | theo thứ tự thêm vào | theo thứ tự thêm vào |
| Key tự định nghĩa | cần `equals` + `hashCode` | cần `__eq__` + `__hash__` | so sánh theo tham chiếu |

Cùng bài đếm từ (cùng kết quả như trên, đã chạy thật):

```python
counts = {}
for word in sentence.split(" "):
    counts[word] = counts.get(word, 0) + 1
```

```javascript
const counts = new Map();
for (const word of sentence.split(" ")) {
  counts.set(word, (counts.get(word) ?? 0) + 1);
}
```

# Tóm tắt

- `HashMap` lưu key → value; tìm theo key trung bình O(1).
- Key duy nhất: `put` key cũ thì ghi đè; `get` không có key thì trả `null`.
- Không đảm bảo thứ tự: cần thứ tự thì `LinkedHashMap` hoặc `TreeMap`.
- Key tự định nghĩa phải có `equals` + `hashCode` (dễ nhất: `record`), và không
  được sửa sau khi `put`.
- Python `dict` và JavaScript `Map` giữ thứ tự thêm vào; `HashMap` thì không.
