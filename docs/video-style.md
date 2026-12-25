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

- Video dài (YouTube): **nhắm 10–15 phút, tối thiểu 8 phút** (Q, 2026-12-23). Bài nhiều
  nội dung thì dài bao nhiêu cũng được; tách thành hai bài khi mỗi phần đứng riêng được.
- Bài ít nội dung thì thêm ví dụ làm từng bước, câu "thử ngay" kèm đáp án, so sánh, lỗi
  hay gặp, lấy từ `lesson.md` và `quiz.md`. Vẫn thiếu thì bổ sung bài học trước.
- **Không lê thê.** Kiểm từng cảnh trước khi duyệt kịch bản:
  - Bỏ cảnh này đi, người xem có mất một ý, ví dụ hoặc câu hỏi mới không? Không mất thì cắt.
  - Không nói lại ý cũ bằng câu khác. Ôn lại thì phải bắt người xem tự trả lời.
  - Đổi kiểu cảnh và cách kể: không quá 3 cảnh liền nhau cùng một bố cục.
  - Mỗi 60–110 s có một khoảnh khắc đổi nhịp: `react`, câu đố, hoặc kết quả bất ngờ.
  - Mỗi phần mở bằng một câu hỏi hoặc tình huống mà phần đó trả lời.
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
| Độ dài | 10–15 phút, tối thiểu 8 | 10–15 phút, tối thiểu 8 |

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

### Cấu trúc một video dài (YouTube, 16:9)

Cập nhật 2026-12-18 theo `docs/specs/2026-12-18-video-style-trends.md`: các
video nhiều view nhất (Kurzgesagt, Fireship, 3Blue1Brown) đều faceless, vào
thẳng vấn đề, hình đổi theo lời đọc, code đi kèm kết quả chạy.

| Phần | Thời lượng | Nội dung | Cảnh (catalog) |
|---|---|---|---|
| Mồi | 0–5 s | Vào thẳng: một câu hỏi, một nghịch lý, một con số, hoặc một lỗi ai cũng gặp. Không chào, không "hôm nay chúng ta sẽ…", không giới thiệu kênh. Khung 0 đã có hình và chữ | `hook` (`stat` nếu mồi là con số) |
| Hứa | 5–20 s | Một câu: xem xong bạn làm được gì (từ "Mục tiêu" của `lesson.md`), kèm tên bài | `title` |
| Khối 1…N | phần lớn video | Mỗi khối một ý: dựng sơ đồ theo lời đọc → code thật → kết quả chạy. Một khối 1–3 phút | `diagram` / `analogy` → `code` → `terminal` |
| Nhịp nghỉ | mỗi 60–90 s | Một phản ứng của mascot (biểu cảm + một câu chữ ngắn) ngay sau một kết quả bất ngờ hoặc một cái bẫy; 2–3 s | `react` |
| So sánh X và Y | 30–60 s | Hai bên có nội dung thật, rồi một dòng "dùng X khi…, dùng Y khi…" | `compare` |
| Lỗi hay gặp | 30–60 s | Sai → lỗi thật → sửa (từ "Lỗi hay gặp" của `lesson.md`) | `mistake` |
| Thử ngay | 15–30 s | Một bài tập nhỏ người xem tự làm với code vừa học (mini-project của khối, kiểu Bro Code) | `code` |
| Chốt | 15–30 s | Tóm lại 3–4 ý, rồi bài tiếp theo trong roadmap | `summary` → `cta` |

### Cấu trúc một video ngắn (TikTok / Shorts, 9:16)

Gọi tên: **video ngắn** (khổ dọc, đăng TikTok / Shorts) và **video dài** (khổ
ngang, đăng YouTube); tên định dạng trong code vẫn là `tiktok` / `youtube`.

Video ngắn là **mồi dẫn sang video dài** (Q, 2026-12-18), nhưng **phải nguyên
vẹn**: giải quyết trọn một vấn đề, người xem xem xong là hiểu và dùng được ngay
điều đó, không phải đoạn cắt dở dang hay chỉ giới thiệu suông. Không quá ngắn:
đủ thời gian cho câu hỏi, lời giải thích và câu trả lời (thường 60–120 s). Chỉ
chọn **một** vấn đề và kể bằng hình, ít code. Phần mở rộng (thêm trường hợp,
code đầy đủ, chạy thử) để dành cho video dài. Kết thúc bằng câu trả lời rõ cho
câu hỏi ở giây đầu, rồi nói bản đầy đủ có link trong mô tả và bình luận.
Không nói "xem đầy đủ trên YouTube" hay nhắc tên nền tảng khác (Q,
2026-12-19).

| Phần | Thời lượng | Nội dung | Cảnh (catalog) |
|---|---|---|---|
| Mồi | 0–3 s | Khung 0 là "poster": chữ lớn nêu câu hỏi hoặc con số, đọc ngay câu mồi; không chào | `hook` |
| Bối cảnh | 3–10 s | Vì sao điều này đáng biết, một câu | `title` hoặc `diagram` |
| Ý chính | phần lớn video | 2–3 ý bằng hình (sơ đồ, ví dụ đời thường, so sánh), mỗi ý 10–25 s | `diagram` / `analogy` / `compare` / `stat` |
| Cú lật | 5–15 s | Một cái bẫy hoặc kết quả bất ngờ, kèm phản ứng mascot | `mistake` + `react` |
| Chốt | 5–10 s | Trả lời câu hỏi ở giây đầu bằng một câu; nói "bản đầy đủ trong mô tả và bình luận" (không nhắc YouTube) | `summary` / `cta` |

Code trong video ngắn: **tối đa 1–2 cảnh**, mỗi cảnh vài dòng (≤ 8 dòng), chỉ phần
đắt nhất (thường là chỗ sai trong `mistake` hoặc kết quả bất ngờ). Phần giảng
code đầy đủ, `terminal`, "Thử ngay" để dành cho video dài. Cấu trúc video dài
ở trên giữ nguyên.

Tổng 60–180 s là vừa; tối đa 5 phút. Phụ đề luôn bật (3–5 từ mỗi trang, từ
đang đọc màu vàng `c-6`), vì nhiều người xem tắt tiếng. Đây là phụ đề đốt vào
hình của video ngắn; video dài không đốt phụ đề, xem mục âm thanh và phụ đề bên dưới.

### Nhịp hình

| | Video dài | Video ngắn |
|---|---|---|
| Một cảnh dài | 10–25 s; cảnh hỏi (`hold: 1s clock`) được ngắn tới 6 s | 6–12 s |
| Khung đứng yên tối đa | 4 s | 3 s |
| Có thay đổi trên màn hình | mỗi 3–5 s | mỗi 1,5–3 s |

(Số đo nhịp cắt thật của các kênh tham khảo: mục "Nhịp cắt đo được" trong
`docs/specs/2026-12-18-video-style-trends.md`.)

Camera:

- Mọi cảnh nội dung trôi chậm (drift) `scale 1 → 1,035` suốt cảnh; có sẵn
  trong các scene gốc, đọc thời lượng từ clip của chính scene.
- Punch-in (phóng vào một dòng code, một node) khi lời đọc chỉ vào đúng chi
  tiết đó; ease `power2.inOut`; tween trên wrapper bên trong clip.
- Không hai tween trên cùng một thuộc tính (một scene đã có zoom riêng thì bỏ
  drift).

### Câu hỏi, khoảng dừng và đáp án

Áp dụng cho mọi video của mọi track (Q, 2026-12-25 và 2026-12-26).

1. **Ba nhịp, hai cảnh.** Cảnh hỏi đọc câu hỏi rồi dừng; cảnh ngay sau là đáp án. Không
   gộp hỏi và đáp vào một cảnh: đáp án sẽ hiện trước khi người xem kịp nghĩ.
2. **Dừng 1–2 giây, có tiếng đồng hồ nhỏ.** Viết `- hold: 1s clock` ở cảnh hỏi; công cụ tự
   đặt tiếng, âm lượng Q đã duyệt nên không đổi. Mọi lời có "bấm dừng", "thử đoán" đều cần
   dòng này. `- hold: 1s` không có `clock` chỉ dùng cho cảnh không hỏi gì.
3. **Không kéo dài khoảng dừng để đủ thời lượng.** Video ngắn hơn mức tối thiểu thì thêm ví
   dụ hoặc câu hỏi mới. Hai cảnh `hold` không đứng liền nhau, và không đặt `hold` ngay
   trước intro: khoảng lặng cộng lại sẽ quá 2 giây.
4. **Hỏi mấy món, đáp đủ từng ấy món**, cả trong lời lẫn trên hình. Câu "Ôn nhanh ba câu"
   phải được đáp "Câu một… Câu hai… Câu ba…", không thay bằng đoạn tóm tắt chung.
5. **Đáp án đặt ở chỗ dễ thấy:** một dòng của `board`, hoặc tiêu đề cảnh ("Tổng bằng 10").
   Cảnh code dùng `code.title`. `board.verdict` chỉ hiện ở kiểu `versus`.
6. **Cảnh hỏi không lộ đáp án** bằng màu, icon hay chữ. Ở cảnh đáp: xanh là đúng, đỏ là sai.

Trước khi dựng, in phiếu cặp hỏi–đáp để soát: `uv run python -m video_tools.answer_pairs
<group>/<track> <thư mục>`. Tiêu chí của người kiểm: `video-engine/tools/REVIEWER.md`, 8m.

### Khi nào dùng 3D

Dùng cảnh `scene-3d` khi **chiều sâu, lớp chồng hoặc việc di chuyển** giúp hiểu nhanh hơn
bảng 2D. Thử hỏi: "bỏ chuyển động đi thì người xem có mất ý không?". Không mất thì dùng `board`.

| Ý cần giải thích | Kiểu | Ví dụ đã dựng |
|---|---|---|
| Lớp trên gọi lớp dưới, việc nặng nằm ở dưới | `stack` | Python 000: Python, thư viện C++, GPU |
| Xét lần lượt từ trên xuống, dừng ở chỗ đúng đầu tiên | `stack`, bi rơi | Python 007, 008: `if`/`elif`, `match`; 014: tìm tên biến; 028: tìm ở lớp cha |
| Tên trỏ sang giá trị khác, hai tên trỏ chung một thứ | `boxes` + `tags` | Python 002: gán lại, đổi chỗ hai biến; 010, 027: `b = a` |
| Vị trí, chỉ số, đoạn cắt | `boxes` có `s` là chỉ số | Python 005: chỉ số từ 0; 010: `fruits[1:3]` |
| Phần tử nào được lấy, phần tử nào bị bỏ | `boxes`, màu `ok` / `warn` | Python 009: `break`, `continue`; 013: set bỏ trùng |
| Chuỗi dài dần từng bước | `boxes` | LLM 001: mỗi vòng thêm một mẩu chữ |

Gợi ý cho track khác, chưa dựng thử: `database` chỉ mục và trang dữ liệu; `queue` tin nhắn
nằm trong hàng, partition và offset; `java` stack và heap; `nodejs` hàng đợi của event loop;
`dsa` con trỏ trái/phải trên mảng, ngăn xếp; `git` nhánh là nhãn gắn trên commit.

- **Không dùng** cho danh sách, so sánh hai bên, con số, hội thoại, hay chỉ để cho đẹp. Bài
  không có ý nào hợp thì không có cảnh 3D (LLM 006 và 012).
- **Giới hạn:** bản dài tối đa 4 cảnh, bản ngắn 1 cảnh; `stack` 2–4 lớp, `boxes` 1–8 khối
  (bản 9:16 tối đa 5). Chữ trên khối thật ngắn, đọc được trong một giây.
- Khối phải sáng đúng từ đang đọc (`at`), nhãn chỉ đúng khối, không khối nào che chữ.
- Xem thử trước khi dựng: `video-engine/tools/lead.sh snap <track> youtube <bài>:<cảnh>`.
  Slot và ví dụ: `video-engine/scenes/scene-3d/spec.md`.

### Tiêu đề và thumbnail

- Tiêu đề theo các mẫu ở mục "Tiêu đề" phía trên; thêm mẫu "X chạy thế nào
  bên trong?" và "Lỗi … mà ai cũng gặp".
- Thumbnail: nền night, tối đa 4 chữ cỡ lớn, một hình chính (logo ngôn ngữ,
  một dòng code nổi bật hoặc con số), một điểm accent. Không mặt người. Chữ trên
  thumbnail không lặp lại nguyên văn tiêu đề.

### Hình ảnh

- **Sơ đồ dựng dần** (kiểu ByteByteGo): mỗi khối hiện ra đúng lúc lời đọc
  nhắc tới nó. Mũi tên chuyển động để chỉ dữ liệu đi đâu. Hợp nhất với track
  `database`, `queue` và phần Spring/FastAPI/Express.
- **Hình vẽ đơn giản** (kiểu minutephysics): khái niệm trừu tượng (biến, tham
  chiếu, vòng lặp sự kiện) vẽ bằng nét đơn giản, không cần hình đẹp.
- Một màn hình chỉ có một ý. Chữ ít, to.
- Tìm sơ đồ, biểu đồ, chuyển cảnh, kiểu phụ đề có sẵn trong
  `/hyperframes-registry` trước khi tự vẽ.
- Bố cục từng cảnh (vùng an toàn, cỡ chữ, hình chính ≥ 60%, vị trí ô) được
  định nghĩa trong `video-engine/scenes/<id>/spec.md` (theo spec §5.3), không
  lặp lại ở đây.
- Âm thanh và chuyển cảnh theo spec §5.4 (whoosh 400–500 ms đỉnh đúng khung
  cắt, tối đa 1 SFX mỗi 4–5 s). Không dùng nhạc nền (BGM): chỉ giọng đọc và SFX.
- Khoảng dừng sau câu hỏi: 1–2 giây, kèm tiếng đồng hồ nhỏ. Xem mục "Câu hỏi, khoảng
  dừng và đáp án".
- Video dài (YouTube) không đốt phụ đề vào hình: bỏ host `captions`, xuất file
  `.srt` bằng `video_tools.srt` để tải lên khi đăng.
- Lời đầu tiên bắt đầu sau ít nhất 0,2 s, để không mất âm đầu.
- Intro chồng lên cảnh trước và cảnh sau: host intro bắt đầu 0,2 s trước khi
  hook kết thúc và cảnh sau bắt đầu ngay khi intro mờ ra (z-index của intro cao hơn).
- Mọi điểm cắt khác cũng hoà cảnh (crossfade 0,4 s): host cảnh sau bắt đầu 0,4 s
  trước khi cảnh trước hết, `z-index` cao hơn, và timeline gốc (`main`) tween
  `opacity` của host đó 0→1 trong 0,4 s; kèm whoosh tại điểm bắt đầu.
- Mỗi cảnh dài bằng lời đọc của nó + 0,8 s (cảnh cuối thêm thời gian đọc kết
  quả). Không để khoảng lặng > 1 s giữa hai câu. Thời lượng `clip` trong scene
  phải bằng thời lượng host, nếu không nội dung tắt sớm và để lại khung trống.

### Giọng và lời

- Giọng Hải Đăng, temperature 0.8, viết kiểu văn nói (xem bước 2 trong
  `docs/video-workflow.md`).
- Gần gũi, có thể đùa nhẹ (kiểu VFacts, Vui Vẻ), nhưng **đúng trước, vui
  sau**: mọi chi tiết kỹ thuật phải khớp `lesson.md` và nguồn của nó.
- Xưng "mình", gọi "các bạn".
- Không dùng từ "ví von", cả trong lời đọc lẫn chữ trên màn hình. Khi so sánh
  với đời thường, dùng cụm từ giảng dạy tự nhiên, đổi theo ngữ cảnh, không cố
  định một từ: "Ví dụ", "Giống như là", "Có thể hiểu là", "Tương tự như"…
  Nhãn của cảnh `analogy` lấy từ slot `analogy.kicker` (mặc định "Ví dụ").

### Video tin tuần

Mỗi file `news/<yyyy>/W<ww>.md` có thể thành một video 5–10 phút, kiểu
tổng hợp hằng tháng của kênh Claude: mỗi tin một cảnh, có nguồn trên màn hình.

## Nhận diện kênh và người dẫn

Avatar và người dẫn (màu: ink `#1F2328`, coral `#D9653B`, peach `#F1DCC9`,
straw `#E8C07D`) gộp bốn nguồn: Claude (nền kem, màu cam đất, tối giản;
không lấy logo hay hình sao), manga (nét mực đậm, chấm tram, đường tốc độ),
anime (nhân vật chibi mắt to có đốm sáng), Việt Nam (nón lá). Khung hình video
theo bộ `code-editorial` (xem bên dưới).

Mọi file nằm trong `video-engine/brand/`:

| File | Dùng cho |
|---|---|
| `avatar.svg` | ảnh đại diện kênh (xuất PNG 800×800 bằng Chromium; ImageMagick không vẽ được mask) |
| `mascot/<biểu cảm>.svg` | chỉ phần đầu của người dẫn, nền trong suốt |
| `mascot/full/<tư thế>.svg` | người dẫn cả người (800×1300), nền trong suốt |
| `build_mascot.py` | sinh lại hai mục trên; sửa nhân vật ở đây, không sửa tay file SVG |
| `frame-sample.html` | khung hình mẫu cũ (kiểu ByteByteGo, không dùng nữa) |
| `fonts/` | EB Garamond, Inter, JetBrains Mono bản đầy đủ, kèm giấy phép OFL |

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

Kênh giữ **faceless** (Q, 2026-12-18): không quay mặt người, mascot không
làm người dẫn trên khung. Mascot xuất hiện ở ba chỗ:

- Mở đầu: `wave` ở góc dưới khung, tối đa 1,5 s, chạy **cùng lúc** với cảnh
  `hook` (không đứng trước nó, để câu mồi vẫn vào trong 3 giây đầu).
- Kết thúc: `wave` trong cảnh `cta`.
- Cảnh `react`: khoảnh khắc hài hoặc bất ngờ, khoảng mỗi 60–90 s ở YouTube và
  một lần ở TikTok, 2–3 s, một biểu cảm kèm một câu chữ ngắn. Không dùng meme hay ảnh, clip của bên thứ ba
(bản quyền; repo và kênh công khai). Không đặt mascot trong cảnh sơ đồ hay
cảnh code: ở đó chỉ có nội dung kỹ thuật.

Tư thế (mỗi tư thế đã gắn sẵn một biểu cảm):

| Tư thế | Biểu cảm | Khi nào |
|---|---|---|
| `stand` | `neutral` | đứng chờ |
| `wave` | `happy` | chào đầu video, chào cuối video |
| `point` | `talk` | giới thiệu chủ đề ở cảnh mở đầu |
| `think` | `thinking` | đặt câu hỏi, trước phần so sánh |
| `cheer` | `happy` | code chạy đúng, chốt ý |
| `shrug` | `oops` | phần Lỗi hay gặp |

**Hình người trong ví dụ** (Q, 2026-12-23): khi cảnh cần một người (minh hoạ, đoạn
chat, nhân vật của tình huống) thì dùng chính mascot, tên gọi **Code Ladder**.
Không vẽ nhân vật khác. Quy tắc "không đặt mascot trong cảnh sơ đồ" vẫn giữ cho
sơ đồ kỹ thuật không có người.

**Khung hình:** bộ `code-editorial` của HyperFrames (Q chọn ngày 2026-12-15,
sau khi bản draft TikTok đầu tiên kiểu ByteByteGo bị chê đơn điệu). Thông số gốc:
`.claude/skills/hyperframes/assets/frame-presets/code-editorial/FRAME.md`. Mỗi
project video trong `video-engine/productions/<track>/<nnn>-<slug>/<format>/`
chép file đó thành `frame.md` ở gốc project, rồi đọc theo
`.claude/skills/hyperframes/references/look.md`.

Bảng màu "xanh đêm" (Q chọn phương án A ngày 2026-12-18, thay bảng kem/san hô
cũ; gần kiểu Fireship, 3Blue1Brown, Kurzgesagt). Nền tối liền với khối code;
xanh trời là "điện áp" (dùng tiết kiệm), vàng hổ phách chỉ cho lỗi và cảnh báo.

| Màu | Mã | Tương phản với nền | Dùng cho |
|---|---|---|---|
| night | `#0F1B2D` | — | nền mặc định, phủ kín khung |
| card / card-strong | `#17283F` / `#1E3350` | — | node, thẻ, vùng gom nội dung |
| code | `#0A1422` | — | khối code và terminal |
| text | `#E8EEF7` | 14.8:1 | chữ chính |
| muted | `#93A6C2` | 7.0:1 | chữ phụ, nhãn mũi tên, viền mảnh (text 12–20%) |
| brand | theo track (mặc định `#4FC3F7`) | — | ngôi sao kicker, pill kicker cảnh `title`, quầng sáng sau mỗi cảnh, con số chính |
| warn | `#FFC857` | 11.2:1 | cảnh báo |

Cập nhật 2026-12-19 (Q: "thiếu màu nên đơn điệu, kém thu hút"): bỏ luật một
accent mỗi khung. Nghiên cứu 6 video (KodeKloud, SuperSimpleDev, Programming
with Mosh, Đất, Gia Huy Code, Learn-AI-with-Walid): cả 6 đều giữ nền tối, rồi
dùng 4–6 màu có nghĩa, tô đặc pill/thẻ hoặc viền màu, giữ logo màu thật, có
quầng sáng nhẹ, và đổi màu node khi trạng thái đổi (lỗi đỏ, đã sửa xanh lá).
Bảng màu mới kết hợp hai cách:

| Màu | Mã | Dùng cho |
|---|---|---|
| c-1 blue | `#4FA8FF` | màu xoay vòng thứ 1 |
| c-2 mint | `#2EE6B0` | màu xoay vòng thứ 2, dấu nhắc terminal, hình trong cảnh analogy |
| c-3 violet | `#B18CFF` | màu xoay vòng thứ 3 |
| c-4 pink | `#FF6FAE` | màu xoay vòng thứ 4, từ nhấn trong cảnh `react` |
| c-5 orange | `#FF9F43` | màu xoay vòng thứ 5, bên trái cảnh `compare` |
| c-6 yellow | `#FFD23F` | màu xoay vòng thứ 6, số lớn cảnh `hook`, từ đang đọc trong phụ đề |
| ok | `#3DDC84` | đúng, đã sửa (thẻ "SỬA" của `mistake`) |
| err | `#FF5C6C` | sai, lỗi (thẻ "SAI" của `mistake`) |

- Xoay vòng `c-1…c-6` theo thứ tự cho các mục cùng loại trong một cảnh: node
  sơ đồ, cột biểu đồ, dòng tóm tắt, bước trong tiêu đề. Một thứ giữ một màu
  suốt cảnh (mũi tên và chấm chạy mang màu của node đích).
- `ok` / `err` chỉ dùng cho đúng / sai, không dùng để xoay vòng.
- Màu thương hiệu theo track: đặt `data-track="<nhóm>/<track>"` trên `<html>`
  của project. java `#FF8A3D`, python `#FFD43B`, nodejs `#6CC24A`, database
  `#4FA8FF`, queue `#FF6FAE`, react `#61DAFB`, react-native `#B18CFF`, llm
  `#2EE6B0`.
- **Theme theo phần đang làm** (Q, 2026-12-24): mỗi ngôn ngữ hoặc công nghệ có một bộ
  màu riêng, lấy tông từ logo của nó, để các playlist không giống nhau. Trong một ngôn
  ngữ, mỗi cấp độ (L0–L4) và mỗi track framework đổi nhẹ màu nền; các bài cùng track và
  cấp độ giữ một màu. `ok`, `err` và màu cú pháp code không đổi theo theme.
  - Khai báo ở `kit.css`: khối `html[data-track^="<nhóm>"]`, thêm `[data-level="L<n>"]`
    cho từng cấp độ. `build_project` tự ghi `data-track` và `data-level`.
  - Đã có: `python` (nền xanh đêm, quầng `#306998` và vàng `#FFD43B` của logo; Q chốt
    2026-12-24: **mọi cấp độ, FastAPI và Django dùng chung một màu này**). `llm` giữ bảng "xanh
    đêm". Track khác: làm bộ màu và cho Q xem mẫu trước video đầu tiên của track đó.
  - **Chữ càng rõ càng tốt** (Q, 2026-12-24): chữ chính trắng, tương phản với thẻ từ 7:1;
    chữ phụ từ 7:1 và đậm hơn; mục đang chờ vẫn phải đọc được. Đặt bằng `--text`,
    `--sub`, `--muted`, `--card`, `--waiting-opacity`, `--weight-display`, `--weight-sub`,
    `--weight-line`, `--size-note` trong khối theme. `llm` giữ giá trị cũ cho đồng đều.
- Nền mỗi cảnh là `--scene-bg`: nền night cộng quầng sáng màu brand ở trên và
  quầng tím nhạt ở góc dưới.
- Logo công nghệ giữ màu gốc, không chuyển trắng đen.

Intro kênh (cảnh `intro`, Q 2026-12-19): một cửa sổ terminal gõ lệnh
`./code-ladder`, Enter, rồi in ra tên kênh (phần sau dấu `-` mang màu brand).
Âm thanh: tiếng gõ phím (`sfx__foley__typing-loop__v1`) khi gõ, tiếng click khi
Enter, rồi `brand/intro-sting.wav` (bản dài) hoặc `brand/intro-sting-short.wav`
(bản 1,5 s đã cắt, có fade-out) khi tên kênh hiện ra. Video ngắn: `intro.mode = short`, 1,5 s, đặt ngay sau
câu mồi (3 giây đầu là để giữ người xem). Video dài: `intro.mode = long`,
3,6 s, có thêm khẩu hiệu, đặt sau phần Hứa.

Màu cú pháp trong khối code (Q, 2026-12-18): giống VS Code của Q (theme mặc
định Dark Modern, màu token lấy từ `dark_plus.json` của VS Code đã cài). Chỉ
dùng bên trong khối code và terminal; đây là màu của nội dung code, không tính
là accent của khung.

| Token | Mã | Ví dụ |
|---|---|---|
| chữ thường, dấu câu | `#D4D4D4` | `{ } ( ) ;` |
| keyword, storage | `#569CD6` | `public static int def class` |
| control | `#C586C0` | `if for while return import` |
| string | `#CE9178` | `"Hello"` |
| number | `#B5CEA8` | `42` |
| function | `#DCDCAA` | `println` `main` |
| type, class | `#4EC9B0` | `String System Integer` |
| variable, parameter | `#9CDCFE` | `x args` |
| constant | `#4FC1FF` | `MAX_SIZE` |
| comment | `#6A9955` | `// ghi chú` |

Dòng đang nói tới trong khối code không đổi màu chữ (để giữ màu cú pháp): nó có
dải nền `card-strong` và vạch brand 6 px ở lề trái.

Avatar kênh và mascot vẫn giữ màu cũ (coral, straw) cho tới khi Q quyết định
đổi.

Font (bản đầy đủ, đủ dấu tiếng Việt, giấy phép OFL) nằm trong
`video-engine/brand/fonts/`. Không dùng font đi kèm bộ preset: chúng thiếu
`ă đ ơ ư` và các dấu đi kèm.

| Giọng | Font | Dùng cho |
|---|---|---|
| tiêu đề | EB Garamond 400 (và Italic) | tiêu đề, câu trích, con số lớn; viết hoa đầu câu, không viết hoa cả chữ |
| thân bài | Inter | lời giải thích, nhãn thẻ, phụ đề |
| chỉ mục | JetBrains Mono | nhãn bài, kicker, đơn vị của con số, code |

- Viền mảnh hoặc viền màu theo bảng trên. Quầng sáng chỉ cho thứ đang được
  nhấn (node đang nói, thẻ đang so sánh, số lớn); không gradient trên chữ.
- Kicker: JetBrains Mono viết hoa, 2–5 chữ, mở đầu bằng dấu ✱ màu san hô.
  Font không có ký tự ✱: vẽ dấu này bằng SVG.
- Nhãn bài: kicker `✱ JAVA #000` phía trên tiêu đề.
- Con số lớn: số bằng EB Garamond, đơn vị bằng JetBrains Mono (`677` `ms`).
- Mỗi cảnh một hình chính, đủ lớn để lấp khung. Sơ đồ lớn dần: mỗi phần hiện
  đúng lúc lời đọc nhắc tới, không hiện cả sơ đồ một lúc.
- Dữ liệu trên sơ đồ là giá trị thật (key, id, số bước), không để ô trống.
- Phụ đề: Inter trên dải tile hoặc ink bo góc, ngắt theo dấu câu của kịch bản.
- Khổ dọc 1080×1920: theo `references/types/vertical.md` của skill
  `hyperframes` (vùng an toàn, chữ to hơn khổ ngang, nhịp nhanh hơn).
- Video `beginner` dùng cùng người dẫn và màu, ít chữ hơn, không có code.

## Nguồn

- Trang YouTube của 7 kênh trên (danh sách video, đọc ngày 2026-12-13).
- [ByteByteGo: cách làm sơ đồ động (bài của người ngoài)](https://dev.to/rahishsaifi/how-to-create-bytebytego-like-animated-diagrams-for-free-4ece)
- [MinutePhysics, Wikipedia](https://en.wikipedia.org/wiki/MinutePhysics)
