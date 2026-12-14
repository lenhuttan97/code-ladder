# Phong cách video

Rút ra từ các kênh Q hay xem. Chỉ học nguyên tắc: không chép logo, nhân vật,
nhạc hiệu hay giao diện của kênh nào. Dùng cùng `docs/video-workflow.md`.

Số liệu kênh lấy từ trang YouTube của từng kênh ngày 2026-12-13 (danh sách
video gần nhất).

## Các kênh tham khảo

| Kênh | Độ dài video gần đây | Học được gì |
|---|---|---|
| [ByteByteGo](https://www.youtube.com/@ByteByteGo) | phần lớn 4–9 phút | Sơ đồ sạch với icon công nghệ quen thuộc. Từng khối hiện ra đúng lúc lời đọc nhắc tới. Mũi tên chuyển động cho thấy dữ liệu đi đâu. Tiêu đề kiểu "How X Actually Works", "X vs Y Explained" |
| [minutephysics](https://www.youtube.com/@MinutePhysics) | phần lớn 3–5 phút | Một video một ý. Hình vẽ tay rất đơn giản (người que). Mở bằng một điều nghịch lý hoặc "kỳ lạ". Khẩu hiệu kênh: giải thích đơn giản thì mới là hiểu |
| [freeCodeCamp.org](https://www.youtube.com/@freecodecamp) | 40 phút đến gần 10 giờ | Học vừa code vừa làm, xây một project thật, chia chương. **Q muốn ngắn hơn:** chỉ lấy cách code-along, cắt thành từng bài ngắn, gộp lại thành playlist |
| [Claude](https://www.youtube.com/@claude) | 1–8 phút | Thiết kế tối giản, gọn. Dạng "X, explained" và tổng hợp hằng tháng ("Everything new in Claude this month"): hợp với video tin tuần từ `news/` |
| [KIẾN THỨC THÚ VỊ Official](https://www.youtube.com/@KI%E1%BA%BENTH%E1%BB%A8CTH%C3%9AV%E1%BB%8AOfficial-i8e) | 10–20 phút | Giọng kể chuyện bằng tiếng Việt về công nghệ, khoa học, kinh doanh. Tiêu đề như lời nói: "Hóa ra…", "Tại sao…" |
| [VFacts](https://www.youtube.com/@VFacts) | 10–22 phút | "Facts nhưng mặn": hài hước mà vẫn đúng. Video đánh số (#1156). Tiêu đề là câu hỏi: "Vì sao…", "Sẽ thế nào nếu…" |
| [Vui Vẻ](https://www.youtube.com/channel/UCw0YZ5HG7zOJsV3ZMRZZwvA) | 16–35 phút | Tiêu đề hứa thời gian: "… trong 16 phút". Có loạt "Đơn giản hóa:". Giọng nhẹ nhàng, vui |

## Áp dụng cho code-ladder

### Độ dài

- YouTube: **5–15 phút, không được ngắn hơn 5 phút.** Gọn như ByteByteGo,
  không dài như freeCodeCamp. 15 phút là mức trung bình, không phải giới hạn
  cứng: vượt một chút vẫn được nếu nội dung cần. Chỉ tách thành hai bài khi
  video dài hẳn ra, mỗi phần đứng riêng được. Ngắn hơn 5 phút thì bổ sung ví
  dụ, so sánh hoặc lỗi hay gặp, hoặc gộp với bài kế bên.
  Nội dung dưới 5 phút chỉ làm TikTok.
- TikTok hay video dọc: **hơn 1 phút, tối đa 5 phút.** Là bản tóm tắt của cả
  bài: lướt qua các ý chính, mỗi ý vài câu, gọn như minutephysics; câu mồi
  trong 3 giây đầu.
- Một track là một playlist. Bài đánh số theo `nnn` của roadmap, ví dụ
  "Java #001".

### Hai loại video: `beginner` và `tech`

Loại video đi theo `level` của bài, không chọn riêng:

- **`beginner`**: bài **L0**. Giải thích kiểu non-tech, cho người mới hoàn toàn.
- **`tech`**: bài **L1–L4**. Đi sâu vào kỹ thuật; càng lên cao càng sâu (bảng
  "Độ sâu theo level" bên dưới).

| | `beginner` (L0) | `tech` (L1–L4) |
|---|---|---|
| Người xem | người mới, chưa biết lập trình | người học lập trình, dev |
| Kênh tham khảo | KIẾN THỨC THÚ VỊ, VFacts, Vui Vẻ, minutephysics | ByteByteGo, freeCodeCamp (bản ngắn), Claude |
| Mở đầu | một chuyện đời thường ("Tại sao Google tìm nhanh vậy?") | một lỗi hoặc một câu hỏi kỹ thuật ("Vì sao câu SELECT này chậm?") |
| Cách giải thích | so sánh với đời thường; thuật ngữ nào cũng phải giải nghĩa ngay | khái niệm trừu tượng giải thích bằng sơ đồ và chuyển động; phần cụ thể bằng code thật và kết quả chạy thật |
| Code trên màn hình | không có, hoặc tối đa một dòng để minh hoạ | bắt buộc, lấy từ `code/` |
| Độ dài | 5–15 phút (trung bình) | 5–15 phút (trung bình) |

Cùng một chủ đề có thể xuất hiện ở cả hai mức. Ví dụ, chủ đề index trong
database:

- `beginner`: "Tại sao tìm một người trong danh bạ lại nhanh?" Danh bạ xếp theo
  tên, nên lật thẳng tới chữ cái đầu. Index chính là "danh bạ" của bảng dữ
  liệu. Không có index thì phải đọc từng trang.
- `tech`: "Index làm câu SELECT nhanh hơn thế nào?" Chạy `EXPLAIN QUERY PLAN`
  trước và sau khi tạo index (ví dụ bên dưới), rồi giải thích B-tree.

### Độ sâu theo level

| Level | Video `tech` phải trả lời |
|---|---|
| L1 | Làm thế nào, và vì sao làm vậy |
| L2 | Đánh đổi giữa các cách; test thế nào |
| L3 | Bên trong chạy ra sao; hiệu năng; thiết kế hệ thống |
| L4 | Cơ chế sâu nhất (spec, source code, cấu trúc dữ liệu bên trong); khi nào quy tắc thông thường sai |

### Phần bắt buộc trong video `tech`

**0. Sơ đồ và chuyển động cho phần trừu tượng.** Cái gì không nhìn thấy được khi
chạy code (bộ nhớ, luồng, thứ tự thực thi, dữ liệu đi qua mạng, cấu trúc dữ liệu
bên trong) thì phải có một **sơ đồ động**, không chỉ nói bằng lời:

- Vẽ trạng thái, rồi cho nó **thay đổi theo thời gian**, đồng bộ với lời đọc.
- Mỗi lúc chỉ một chuyển động. Chậm lại ở khoảnh khắc quan trọng.
- Một màu cho một loại thứ trong suốt video (ví dụ: request luôn màu xanh).
- Sau sơ đồ, nối về code: "chuyển động vừa rồi là dòng code này".

| Track | Khái niệm cần sơ đồ động |
|---|---|
| java | heap và stack, garbage collector, thread và `synchronized` |
| python | tham chiếu và biến, GIL, vòng lặp `asyncio` |
| nodejs | event loop, callback queue và microtask |
| database | tìm trong B-tree, transaction và MVCC, lock |
| queue | message đi qua exchange, partition và consumer group, ack và retry |


**1. Ví dụ code cụ thể.** Mọi đoạn code trên màn hình phải là code thật trong
`code/`, đã chạy và có test. Chiếu cả **kết quả chạy**, không chỉ code. Khi nói
về một lỗi: chiếu bản sai, kết quả sai, rồi bản sửa.

Ví dụ (đã chạy với SQLite trên máy này):

```sql
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;
-- SCAN orders                         ← đọc toàn bộ bảng
CREATE INDEX idx_orders_customer ON orders (customer_id);
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;
-- SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
```

**2. Phần so sánh "X và Y".** Mỗi khi có hai cách làm cùng một việc, có một cảnh
so sánh: hai cột cạnh nhau, rồi một dòng "dùng X khi…, dùng Y khi…". Ví dụ cặp
nên so sánh:

| Track | Cặp so sánh |
|---|---|
| java | `ArrayList` và `LinkedList`; JPA `LAZY` và `EAGER` |
| python | `list` và `tuple`; `def` và `async def` trong FastAPI |
| nodejs | callback, Promise và `async`/`await` |
| database | PostgreSQL, MySQL và SQLite; có index và không index |
| queue | RabbitMQ và Kafka; at-least-once và exactly-once |

**3. So sánh giữa các ngôn ngữ.** Khi chủ đề có ở nhiều track (đọc file, xử lý
lỗi, gọi HTTP, kết nối database, kết nối queue), làm một cảnh cùng một việc
viết bằng Java, Python và Node.js, đặt cạnh nhau. Chỉ ra chỗ giống, chỗ khác,
và cái bẫy riêng của từng ngôn ngữ. Code để trong `code/java/`, `code/python/`,
`code/nodejs/` của bài, mỗi thư mục có test riêng.

Ví dụ (đã chạy trên máy này): đếm số dòng của file `data.txt` có 3 dòng, kết
thúc bằng dấu xuống dòng.

```java
// Java: in ra 3
try (var lines = Files.lines(Path.of("data.txt"))) {
    System.out.println(lines.count());
}
```

```python
# Python: in ra 3
with open("data.txt", encoding="utf-8") as f:
    print(sum(1 for _ in f))
```

```js
// Node.js: in ra 4, vì split("\n") tạo thêm một phần tử rỗng sau dấu xuống dòng cuối
const text = await readFile("data.txt", "utf8");
console.log(text.split("\n").length);
```

Cái bẫy của Node.js ở đây chính là điểm nhấn của cảnh so sánh.

### Phần bắt buộc trong video `beginner`

- Ít nhất một **so sánh đời thường** cho mỗi khái niệm (danh bạ, mục lục sách,
  hàng đợi ở quầy, bưu điện).
- Thuật ngữ tiếng Anh nào xuất hiện thì giải nghĩa ngay trong câu đó.
- Một cảnh "trong thực tế": cái app hay dịch vụ quen thuộc nào đang dùng nó
  (chỉ nêu điều đã kiểm chứng, có nguồn).

### Tiêu đề

Viết tiếng Việt, như lời nói, hứa một điều cụ thể:

- "Tại sao …?" / "Vì sao …?"
- "… hoạt động thế nào?" (kiểu "How X actually works")
- "X và Y khác nhau chỗ nào?" (kiểu "X vs Y")
- "Sẽ thế nào nếu …?"
- "Hiểu … trong N phút" (chỉ dùng khi video thật sự dài N phút)

Không giật tít sai sự thật.

### Cấu trúc một video YouTube

| Phần | Thời lượng | Nội dung |
|---|---|---|
| Mồi | 0–15 s | Một câu hỏi, một nghịch lý, hoặc một lỗi ai cũng gặp |
| Hứa | 15–30 s | Một câu: xem xong bạn sẽ làm được gì (lấy từ "Mục tiêu" của `lesson.md`) |
| Giải thích | phần lớn video | Dựng sơ đồ từng bước theo lời đọc |
| Code | 1–3 phút | Chạy ví dụ thật trong `code/`. Code to, tô sáng từng dòng đang nói |
| Lỗi hay gặp | 30–60 s | Lấy từ "Lỗi hay gặp" của `lesson.md` |
| Chốt | 15–30 s | Tóm lại một câu, rồi giới thiệu bài tiếp theo trong roadmap |

TikTok giữ: Mồi, tóm tắt các ý chính của phần Giải thích, Chốt.

### Hình ảnh

- **Sơ đồ dựng dần** (kiểu ByteByteGo): mỗi khối hiện ra đúng lúc lời đọc
  nhắc tới nó. Mũi tên chuyển động để chỉ dữ liệu đi đâu. Hợp nhất với track
  `database`, `queue` và phần Spring/FastAPI/Express.
- **Hình vẽ đơn giản** (kiểu minutephysics): khái niệm trừu tượng (biến, tham
  chiếu, vòng lặp sự kiện) vẽ bằng nét đơn giản, không cần hình đẹp.
- Một màn hình chỉ có một ý. Chữ ít, to.
- Tìm sơ đồ, biểu đồ, chuyển cảnh, kiểu phụ đề có sẵn trong
  `/hyperframes-registry` trước khi tự vẽ.

### Giọng và lời

- Giọng Hải Đăng, temperature 0.8, viết kiểu văn nói (xem bước 2 trong
  `docs/video-workflow.md`).
- Gần gũi, có thể đùa nhẹ (kiểu VFacts, Vui Vẻ), nhưng **đúng trước, vui
  sau**: mọi chi tiết kỹ thuật phải khớp `lesson.md` và nguồn của nó.
- Xưng "mình", gọi "các bạn".

### Video tin tuần

Mỗi file `news/<yyyy>/W<ww>.md` có thể thành một video 5–10 phút, kiểu
tổng hợp hằng tháng của kênh Claude: mỗi tin một cảnh, có nguồn trên màn hình.

## Nhận diện kênh và người dẫn

Avatar và người dẫn (màu: ink `#1F2328`, coral `#D9653B`, peach `#F1DCC9`,
straw `#E8C07D`) gộp bốn nguồn: Claude (nền kem, màu cam đất, tối giản;
không lấy logo hay hình sao), manga (nét mực đậm, chấm tram, đường tốc độ),
anime (nhân vật chibi mắt to có đốm sáng), Việt Nam (nón lá). Khung hình video
thì theo phong cách tech (xem bên dưới).

Mọi file nằm trong `video-engine/brand/`:

| File | Dùng cho |
|---|---|
| `avatar.svg` | ảnh đại diện kênh (xuất PNG 800×800 bằng Chromium; ImageMagick không vẽ được mask) |
| `mascot/<biểu cảm>.svg` | chỉ phần đầu của người dẫn, nền trong suốt |
| `mascot/full/<tư thế>.svg` | người dẫn cả người (800×1300), nền trong suốt |
| `build_mascot.py` | sinh lại hai mục trên; sửa nhân vật ở đây, không sửa tay file SVG |
| `frame-sample.html` | khung hình mẫu 1920×1080 cho cảnh sơ đồ của video `tech` (không có người dẫn) |

**Người dẫn:** cậu bé chibi đội nón lá có chữ `</>`, đeo kính vuông to, má
ửng bằng nét `///`, mặc hoodie và quần jean. Lời nói nằm ở phụ đề.

| Biểu cảm | Khi nào |
|---|---|
| `neutral` | đứng chờ, nghe |
| `talk` | đang đọc lời; đổi qua lại với `neutral` theo nhịp giọng đọc |
| `happy` | chốt ý, code chạy đúng |
| `surprised` | phần Mồi, kết quả bất ngờ (như cái bẫy `split("\n")` của Node.js) |
| `thinking` | đặt câu hỏi, trước phần so sánh X và Y |
| `oops` | phần Lỗi hay gặp, bản code sai |

Người dẫn xuất hiện **ít**: cảnh mở đầu (`wave`), cảnh kết thúc (`wave`) và
tối đa một hai khoảnh khắc trong video (ví dụ `shrug` ở phần Lỗi hay gặp).
Không đặt người dẫn trong cảnh sơ đồ hay cảnh code: ở đó chỉ có nội dung kỹ
thuật.

Tư thế (mỗi tư thế đã gắn sẵn một biểu cảm):

| Tư thế | Biểu cảm | Khi nào |
|---|---|---|
| `stand` | `neutral` | đứng chờ |
| `wave` | `happy` | chào đầu video, chào cuối video |
| `point` | `talk` | giới thiệu chủ đề ở cảnh mở đầu |
| `think` | `thinking` | đặt câu hỏi, trước phần so sánh |
| `cheer` | `happy` | code chạy đúng, chốt ý |
| `shrug` | `oops` | phần Lỗi hay gặp |

**Khung hình:** phong cách tech kiểu ByteByteGo. Chất anime, manga và màu kem,
cam đất chỉ nằm ở avatar và người dẫn, không dùng cho khung hình.

Màu khung hình: đen, xám và **một** màu nhấn. Không dùng đỏ hay xanh lá để
phân biệt hai cách; khác biệt nằm ở nội dung (số bước, Big-O), không ở màu.

| Màu | Mã | Dùng cho |
|---|---|---|
| ink | `#111827` | chữ chính, dải phụ đề |
| gray | `#6B7280` / `#9CA3AF` | chú thích, mũi tên, viền khối |
| line / panel | `#E5E7EB` / `#F9FAFB` | viền và nền nhạt của vùng nhóm |
| blue (nhấn) | `#2563EB` | chỉ cho thứ đang nói tới: kết quả, cách tốt hơn, nhãn bài |

- Nền trắng. Không chấm tram, không đường tốc độ, không bóng đổ.
- Nhãn bài: chữ xanh dương `TRACK #nnn` phía trên tiêu đề.
- Mỗi cảnh một ý. Sơ đồ đọc từ trái sang phải: đầu vào → các nhánh → kết quả.
- Khối bo góc 8–12px, nền trắng, viền xám. Chỉ khối đang nói tới tô đặc xanh dương.
- Dữ liệu trên sơ đồ là giá trị thật (key, id, số bước), không để ô trống.
- Đánh số bước (1, 2, 3, màu xám) và ghi độ phức tạp (`O(N)`, `O(log N)`) khi có.
- Phụ đề: chữ trắng trên dải ink bo góc, giữa đáy màn hình.
- Chữ: Noto Sans (đủ dấu tiếng Việt); code và giá trị: DejaVu Sans Mono.
- Video `beginner` dùng cùng người dẫn và màu, ít chữ hơn, không có code.

## Nguồn

- Trang YouTube của 7 kênh trên (danh sách video, đọc ngày 2026-12-13).
- [ByteByteGo: cách làm sơ đồ động (bài của người ngoài)](https://dev.to/rahishsaifi/how-to-create-bytebytego-like-animated-diagrams-for-free-4ece)
- [MinutePhysics, Wikipedia](https://en.wikipedia.org/wiki/MinutePhysics)
