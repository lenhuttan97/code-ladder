---
title: "Tìm kiếm ngữ nghĩa với pgvector"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/022-embeddings
  - tracks/database/core/L2-mid/024-sql-from-code
status: verified
scene3d: null
sources:
  - https://github.com/pgvector/pgvector
  - https://www.postgresql.org/docs/current/textsearch-controls.html  # to_tsvector, plainto_tsquery, ts_rank
  - https://hub.docker.com/r/pgvector/pgvector  # image dùng trong bài
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tạo cột `VECTOR` trong PostgreSQL, ghi vector và tìm các dòng gần nhất bằng `<=>`.
2. So tìm theo từ khóa với tìm theo vector trên cùng một bộ câu hỏi.
3. Đọc `EXPLAIN` để biết truy vấn có dùng index HNSW không.
4. Lọc theo cột thường cùng lúc với sắp theo độ gần.

# Giải thích

Bài 022 giữ vector trong một list và so với từng câu một. Ứng dụng thật cần lưu vector cạnh dữ liệu, lọc theo chủ đề hay người dùng, và không tính lại mỗi lần chạy. `database/core#024` đã gọi SQL từ code bằng tham số ràng buộc; bài này dùng đúng cách đó.

## pgvector

**pgvector** là phần mở rộng cho PostgreSQL. Nó thêm kiểu `vector(n)` và các phép đo khoảng cách. Bài này dùng image `pgvector/pgvector:1.0.0-pg18`.

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

| Toán tử | Đo | Lớp toán tử cho index |
|---|---|---|
| `<=>` | khoảng cách cosine = 1 − cosine similarity | `vector_cosine_ops` |
| `<->` | khoảng cách L2 (đường thẳng) | `vector_l2_ops` |
| `<#>` | tích vô hướng, đổi dấu | `vector_ip_ops` |

Đây là **khoảng cách**: càng nhỏ càng giống. Vì vậy "gần nhất" là `ORDER BY ... <=> ... LIMIT k`, thứ tự tăng dần.

## Tìm chính xác và tìm gần đúng

Không có index, PostgreSQL tính khoảng cách tới mọi dòng rồi sắp: đúng tuyệt đối, chậm dần khi bảng lớn. **HNSW** là index dạng đồ thị: nhanh hơn nhiều, đổi lại có thể bỏ sót vài kết quả. Tỉ lệ tìm lại được so với tìm chính xác gọi là **recall** của index.

## Tìm theo từ khóa

PostgreSQL có sẵn full-text search. `to_tsvector('simple', content)` tách văn bản thành từ; cấu hình `simple` chỉ đổi sang chữ thường, không biết tiếng Việt, nên mỗi âm tiết là một "từ". `plainto_tsquery` nối các từ bằng AND. Câu hỏi dài hiếm khi khớp đủ mọi âm tiết, nên bài đổi thành OR.

# Ví dụ

## Ví dụ mẫu (I Do): một bảng, hai cách tìm

Kho có 20 câu: 16 câu của bài 022 gắn thêm chủ đề, và 4 câu chứa mã lỗi (tất cả ở `data.py`). Vector của `e5` được ghi sẵn trong `vectors.json` bằng `make_vectors.py`.

`db.py` tạo **bảng tạm**, nên mỗi kết nối có kho riêng và không để lại gì:

```python
def connect():
    """A connection holding a temporary `docs` table with every document."""
    conn = psycopg.connect(autocommit=True)
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    conn.execute("""
        CREATE TEMP TABLE docs (
            id INTEGER PRIMARY KEY,
            topic TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding VECTOR(384) NOT NULL
        )
    """)
    for i, ((topic, content), vector) in enumerate(zip(DOCS, VECTORS["docs"], strict=True)):
        conn.execute("INSERT INTO docs VALUES (%s, %s, %s, %s)", (i, topic, content, literal(vector)))
    return conn
```

Vector được gửi dưới dạng chuỗi `[0.1,0.2,...]` qua tham số ràng buộc, rồi ép sang `vector`:

```python
def semantic_search(conn, vector, limit=3):
    """(id, distance, content), nearest first."""
    return conn.execute(
        """
        SELECT id, embedding <=> %(q)s::vector AS distance, content
        FROM docs
        ORDER BY embedding <=> %(q)s::vector
        LIMIT %(limit)s
        """,
        {"q": literal(vector), "limit": limit},
    ).fetchall()


def keyword_search(conn, text, limit=3):
    """(id, score, content): documents sharing at least one word with the text."""
    return conn.execute(
        """
        SELECT id, ts_rank(to_tsvector('simple', content), query) AS score, content
        FROM docs,
             (SELECT replace(plainto_tsquery('simple', %(text)s)::text, '&', '|')::tsquery AS query) AS words
        WHERE to_tsvector('simple', content) @@ query
        ORDER BY score DESC, id
        LIMIT %(limit)s
        """,
        {"text": text, "limit": limit},
    ).fetchall()
```

`demo.py`:

```python
from data import QUERIES
from db import VECTORS, connect, keyword_search, semantic_search

with connect() as conn:
    for i in (0, 5):
        print("Hỏi:", QUERIES[i])
        print("  Từ khóa:")
        for _, score, content in keyword_search(conn, QUERIES[i]):
            print(f"    {score:.3f}  {content}")
        print("  Vector:")
        for _, distance, content in semantic_search(conn, VECTORS["queries"][i]):
            print(f"    {distance:.3f}  {content}")
```

```
Hỏi: Tôi quên pass thì làm sao?
  Từ khóa:
    0.010  Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.
    0.010  Chúng tôi chấp nhận thẻ ngân hàng và ví điện tử.
  Vector:
    0.165  Muốn xóa tài khoản, hãy gửi yêu cầu cho bộ phận hỗ trợ.
    0.170  Đổi mật khẩu trong mục Cài đặt, phần Bảo mật.
    0.170  Kiểm tra tình trạng đơn bằng mã vận đơn trên trang theo dõi.
Hỏi: Mua về không ưng thì đem đổi được tới khi nào?
  Từ khóa:
    0.006  Đổi mật khẩu trong mục Cài đặt, phần Bảo mật.
    0.006  Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.
    0.006  Sản phẩm điện tử được bảo hành 12 tháng.
  Vector:
    0.158  Bạn có thể trả hàng trong vòng 30 ngày kể từ khi nhận.
    0.172  Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.
    0.175  Cửa hàng mở cửa từ 8 giờ sáng đến 9 giờ tối.
```

Hai điều thấy được ngay:

- Từ khóa trả về câu trùng những âm tiết vô nghĩa như "tôi", "làm". Điểm thấp và bằng nhau là dấu hiệu.
- Vector không phải lúc nào cũng đúng nhất: với câu quên mật khẩu, câu đúng đứng thứ hai, sau câu về xóa tài khoản.

Một ví dụ chưa đủ, nên đếm trên cả hai nhóm câu hỏi:

`compare.py`:

```python
from data import CODE_QUERIES, QUERIES
from db import VECTORS, connect, keyword_search, semantic_search


def hits(rows_per_query, right_ids, k):
    return sum(right in [row[0] for row in rows[:k]] for rows, right in zip(rows_per_query, right_ids))


with connect() as conn:
    groups = [
        ("diễn đạt khác", QUERIES, VECTORS["queries"], range(len(QUERIES))),
        ("mã lỗi", [q for q, _ in CODE_QUERIES], VECTORS["code_queries"], [d for _, d in CODE_QUERIES]),
    ]
    for label, texts, vectors, right_ids in groups:
        by_word = [keyword_search(conn, text) for text in texts]
        by_vector = [semantic_search(conn, vector) for vector in vectors]
        print(f"{label} ({len(texts)} câu)")
        for name, rows in [("từ khóa", by_word), ("vector", by_vector)]:
            print(f"  {name:8} top-1 {hits(rows, right_ids, 1):>2}   top-3 {hits(rows, right_ids, 3):>2}")
```

```
diễn đạt khác (16 câu)
  từ khóa  top-1  5   top-3 11
  vector   top-1 12   top-3 15
mã lỗi (4 câu)
  từ khóa  top-1  4   top-3  4
  vector   top-1  4   top-3  4
```

Với câu diễn đạt khác chữ, vector đứng đầu đúng 12 trên 16, từ khóa 5. Với mã lỗi, cả hai đúng hết trên 4 câu. Nhìn khoảng cách thì thấy vector phân biệt các mã không rõ bằng:

```
Từ khóa 'E-1042':
  0.061  Lỗi E-1042: ngân hàng từ chối thanh toán.
  0.030  Lỗi E-1024: phiên đăng nhập đã hết hạn.
  0.030  Lỗi E-2041: địa chỉ giao hàng không hợp lệ.
Vector 'E-1042':
  0.139  Lỗi E-1042: ngân hàng từ chối thanh toán.
  0.168  Lỗi E-1024: phiên đăng nhập đã hết hạn.
  0.171  Lỗi E-4012: kho đã hết sản phẩm.
```

`code_query.py` in ra như trên. Câu đúng cách câu thứ hai không xa (0.139 so với 0.168), vì các câu lỗi giống nhau gần hết, chỉ khác mấy chữ số. Kho của bạn càng nhiều mã gần nhau thì càng nên thử tìm theo từ khóa. Bài 026 ghép hai cách lại.

## Index và EXPLAIN

`plan.py` tạo index HNSW cho cosine rồi hỏi PostgreSQL cách nó chạy ba câu `ORDER BY`. Bảng có 20 dòng nên đọc cả bảng rẻ hơn; `enable_seqscan = off` chỉ để ép lộ ra index có dùng được hay không.

```python
def plan(conn, order_by):
    """The plan's node lines, without the long vector constants."""
    rows = conn.execute(
        f"EXPLAIN (COSTS OFF) SELECT content FROM docs ORDER BY {order_by} LIMIT 3",
        {"q": literal(VECTORS["queries"][0])},
    ).fetchall()
    return [line for (line,) in rows if "Order By:" not in line and "Sort Key:" not in line]
```

```
<=> (cosine, đúng với index)
    Limit
      ->  Index Scan using docs_embedding on docs
<-> (L2, khác với index)
    Limit
      ->  Sort
            ->  Seq Scan on docs
                  Disabled: true
1 - (<=>) DESC
    Limit
      ->  Sort
            ->  Seq Scan on docs
                  Disabled: true
```

Chỉ câu đầu dùng `docs_embedding`. Index được tạo cho một toán tử và một chiều sắp; câu khác toán tử, hoặc sắp theo biểu thức `1 - (...)` giảm dần, phải đọc cả bảng (`Disabled: true` nghĩa là PostgreSQL đành dùng cách đã bị tắt).

## Cùng làm (We Do): chỉ tìm trong một chủ đề

Người hỏi đang ở trang giao hàng. Điền hai chỗ trống:

```python
def search_in_topic(conn, vector, topic, limit=3):
    return conn.execute(
        "SELECT id, content FROM docs WHERE ____ = %(topic)s ORDER BY embedding ____ %(q)s::vector LIMIT %(limit)s",
        {"topic": topic, "q": literal(vector), "limit": limit},
    ).fetchall()
```

Gợi ý: cột phân loại nằm trong `CREATE TABLE` ở trên; toán tử phải khớp với cách các vector được so.

Đáp án: `topic` và `<=>`.

Với index HNSW, điều kiện `WHERE` được áp **sau** khi quét index. Từ pgvector 1.0, HNSW mặc định quét tiếp (iterative scan) cho tới khi đủ số dòng hoặc chạm giới hạn; bản cũ hơn có thể trả ít hơn `LIMIT`. Khi lọc chỉ giữ rất ít dòng, index B-tree trên cột lọc cho kết quả chính xác và thường đủ nhanh.

## Tự làm (You Do)

1. `search_with_similarity`: trả về `1 - khoảng cách` để hiển thị độ giống, vẫn phải dùng được index.
2. `similar_documents(conn, doc_id)`: "bài liên quan" của một tài liệu, không gồm chính nó.
3. `within(conn, vector, max_distance)`: chỉ lấy kết quả gần hơn một mức. Kết quả được phép rỗng.

Lời giải (`exercises.py`, kiểm tra bằng `test_search.py`):

```python
def search_with_similarity(conn, vector, limit=3):
    """(id, similarity) with similarity = 1 - cosine distance, most similar first."""
    return conn.execute(
        """
        SELECT id, 1 - (embedding <=> %(q)s::vector) AS similarity
        FROM docs
        ORDER BY embedding <=> %(q)s::vector
        LIMIT %(limit)s
        """,
        {"q": literal(vector), "limit": limit},
    ).fetchall()


def similar_documents(conn, doc_id, limit=3):
    """Ids of the documents closest to one document, excluding itself."""
    rows = conn.execute(
        """
        SELECT other.id FROM docs AS this JOIN docs AS other ON other.id <> this.id
        WHERE this.id = %s
        ORDER BY other.embedding <=> this.embedding
        LIMIT %s
        """,
        (doc_id, limit),
    ).fetchall()
    return [row[0] for row in rows]


def within(conn, vector, max_distance):
    """Ids closer than max_distance, nearest first; may be empty."""
    rows = conn.execute(
        """
        SELECT id FROM docs
        WHERE embedding <=> %(q)s::vector < %(max)s
        ORDER BY embedding <=> %(q)s::vector
        """,
        {"q": literal(vector), "max": max_distance},
    ).fetchall()
    return [row[0] for row in rows]
```

Bài 1 sắp theo khoảng cách tăng dần, chỉ đổi giá trị hiển thị. Bài 3 đơn giản cho bảng nhỏ; README của pgvector khuyên với HNSW nên đặt điều kiện khoảng cách ra ngoài một CTE `MATERIALIZED`.

# Lỗi hay gặp

**Sai số chiều.** Cột khai `vector(384)`, vector đưa vào đến từ mô hình 768 chiều:

`broken_dimensions.py`:

```python
from db import connect, literal

with connect() as conn:
    other = [0.1] * 768  # a vector from a different model
    conn.execute("INSERT INTO docs VALUES (99, 'store', 'thử', %s)", (literal(other),))
```

```
Traceback (most recent call last):
  File "broken_dimensions.py", line 5, in <module>
    conn.execute("INSERT INTO docs VALUES (99, 'store', 'thử', %s)", (literal(other),))
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.14/site-packages/psycopg/connection.py", line 316, in execute
    raise ex.with_traceback(None)
psycopg.errors.DataException: expected 384 dimensions, not 768
```

PostgreSQL chặn được vì số chiều khác nhau. Hai mô hình cùng số chiều thì không ai chặn: hãy lưu tên mô hình và đổi mô hình thì ghi lại toàn bộ.

**Sắp giảm dần vì tưởng là điểm số.**

`misconception_order.py`:

```python
from db import VECTORS, connect, literal

with connect() as conn:
    rows = conn.execute(
        "SELECT embedding <=> %(q)s::vector AS distance, content FROM docs ORDER BY distance DESC LIMIT 3",
        {"q": literal(VECTORS["queries"][0])},
    ).fetchall()
    for distance, content in rows:
        print(f"{distance:.3f}  {content}")
```

```
0.219  Cửa hàng mở cửa từ 8 giờ sáng đến 9 giờ tối.
0.212  Bãi đỗ xe máy ở tầng hầm, miễn phí cho khách mua hàng.
0.203  Phí giao hàng nội thành là 20.000 đồng.
```

Truy vấn chạy, và trả đúng ba câu **xa** nhất với câu hỏi về mật khẩu.

**Index một kiểu, truy vấn kiểu khác.** Index `vector_l2_ops` mà tìm bằng `<=>`, hoặc sắp theo `1 - (...) DESC`: không có lỗi, chỉ chậm khi bảng lớn. Kiểm tra bằng `EXPLAIN` như ở trên.

**Tưởng index không đổi kết quả.** Index thường (B-tree) chỉ đổi tốc độ. Index HNSW tìm gần đúng nên có thể đổi cả kết quả. Đo recall bằng cách so với truy vấn không dùng index, trên dữ liệu của bạn.

# Tóm tắt

- `vector(n)` lưu vector; `<=>` là khoảng cách cosine, nhỏ là gần.
- `ORDER BY embedding <=> q LIMIT k` là dạng dùng được index `vector_cosine_ops`.
- Trên bộ thử, vector thắng rõ khi câu hỏi dùng chữ khác; với mã chính xác, từ khóa tách kết quả dứt khoát.
- HNSW đổi một phần độ chính xác lấy tốc độ.

Bài tiếp theo: `024-chunking`, chia tài liệu dài thành đoạn trước khi embedding.
