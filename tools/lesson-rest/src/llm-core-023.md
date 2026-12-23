title: Tìm kiếm ngữ nghĩa với pgvector
+ https://www.postgresql.org/docs/current/textsearch-controls.html  # to_tsvector, plainto_tsquery, ts_rank
+ https://hub.docker.com/r/pgvector/pgvector  # image dùng trong bài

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

@@func db.py connect

Vector được gửi dưới dạng chuỗi `[0.1,0.2,...]` qua tham số ràng buộc, rồi ép sang `vector`:

@@func db.py semantic_search,keyword_search

@@code demo.py

@@out demo.py

Hai điều thấy được ngay:

- Từ khóa trả về câu trùng những âm tiết vô nghĩa như "tôi", "làm". Điểm thấp và bằng nhau là dấu hiệu.
- Vector không phải lúc nào cũng đúng nhất: với câu quên mật khẩu, câu đúng đứng thứ hai, sau câu về xóa tài khoản.

Một ví dụ chưa đủ, nên đếm trên cả hai nhóm câu hỏi:

@@code compare.py

@@out compare.py

Với câu diễn đạt khác chữ, vector đứng đầu đúng 12 trên 16, từ khóa 5. Với mã lỗi, cả hai đúng hết trên 4 câu. Nhìn khoảng cách thì thấy vector phân biệt các mã không rõ bằng:

@@out code_query.py

`code_query.py` in ra như trên. Câu đúng cách câu thứ hai không xa (0.139 so với 0.168), vì các câu lỗi giống nhau gần hết, chỉ khác mấy chữ số. Kho của bạn càng nhiều mã gần nhau thì càng nên thử tìm theo từ khóa. Bài 026 ghép hai cách lại.

## Index và EXPLAIN

`plan.py` tạo index HNSW cho cosine rồi hỏi PostgreSQL cách nó chạy ba câu `ORDER BY`. Bảng có 20 dòng nên đọc cả bảng rẻ hơn; `enable_seqscan = off` chỉ để ép lộ ra index có dùng được hay không.

@@func plan.py plan

@@out plan.py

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

@@func exercises.py search_with_similarity,similar_documents,within

Bài 1 sắp theo khoảng cách tăng dần, chỉ đổi giá trị hiển thị. Bài 3 đơn giản cho bảng nhỏ; README của pgvector khuyên với HNSW nên đặt điều kiện khoảng cách ra ngoài một CTE `MATERIALIZED`.

# Lỗi hay gặp

**Sai số chiều.** Cột khai `vector(384)`, vector đưa vào đến từ mô hình 768 chiều:

@@code broken_dimensions.py

@@out broken_dimensions.py

PostgreSQL chặn được vì số chiều khác nhau. Hai mô hình cùng số chiều thì không ai chặn: hãy lưu tên mô hình và đổi mô hình thì ghi lại toàn bộ.

**Sắp giảm dần vì tưởng là điểm số.**

@@code misconception_order.py

@@out misconception_order.py

Truy vấn chạy, và trả đúng ba câu **xa** nhất với câu hỏi về mật khẩu.

**Index một kiểu, truy vấn kiểu khác.** Index `vector_l2_ops` mà tìm bằng `<=>`, hoặc sắp theo `1 - (...) DESC`: không có lỗi, chỉ chậm khi bảng lớn. Kiểm tra bằng `EXPLAIN` như ở trên.

**Tưởng index không đổi kết quả.** Index thường (B-tree) chỉ đổi tốc độ. Index HNSW tìm gần đúng nên có thể đổi cả kết quả. Đo recall bằng cách so với truy vấn không dùng index, trên dữ liệu của bạn.

# Tóm tắt

- `vector(n)` lưu vector; `<=>` là khoảng cách cosine, nhỏ là gần.
- `ORDER BY embedding <=> q LIMIT k` là dạng dùng được index `vector_cosine_ops`.
- Trên bộ thử, vector thắng rõ khi câu hỏi dùng chữ khác; với mã chính xác, từ khóa tách kết quả dứt khoát.
- HNSW đổi một phần độ chính xác lấy tốc độ.

Bài tiếp theo: `024-chunking`, chia tài liệu dài thành đoạn trước khi embedding.
=====QUIZ
# Quiz: Tìm kiếm ngữ nghĩa với pgvector

Trả lời mà không mở lại bài.

1. `<=>` trả về gì? Hai vector cùng hướng thì giá trị là bao nhiêu?
2. Viết câu SQL lấy 5 tài liệu gần nhất với tham số `q`.
3. Câu `ORDER BY embedding <=> q DESC LIMIT 3` trả về gì?
4. Index được tạo bằng `vector_cosine_ops`. Nêu hai cách viết `ORDER BY` khiến nó không được dùng.
5. Vì sao truy vấn có HNSW có thể trả kết quả khác truy vấn không có index?
6. Khi nào tìm theo từ khóa vẫn đáng giữ cạnh tìm theo vector?
7. Cột `vector(384)` nhận một vector 768 chiều thì sao? Còn vector 384 chiều của một mô hình khác?
8. Cấu hình full-text `simple` làm gì với câu tiếng Việt?

<details><summary>Đáp án gợi ý</summary>

1. Khoảng cách cosine, bằng 1 trừ cosine similarity. Cùng hướng là 0. Sai hay gặp: trả lời 1.
2. `SELECT content FROM docs ORDER BY embedding <=> %(q)s::vector LIMIT 5`.
3. Ba tài liệu xa nhất.
4. Dùng toán tử khác (`<->`, `<#>`), hoặc sắp theo `1 - (...)` giảm dần.
5. HNSW tìm gần đúng, có thể bỏ sót.
6. Mã lỗi, mã sản phẩm, tên riêng: cần khớp đúng chữ.
7. 768 chiều: báo lỗi. Cùng 384 chiều: nhận, nhưng khoảng cách vô nghĩa.
8. Tách theo khoảng trắng và dấu câu, đổi chữ thường; không hiểu từ ghép hay từ dừng.

</details>
