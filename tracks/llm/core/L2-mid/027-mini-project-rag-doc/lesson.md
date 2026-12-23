---
title: "Mini-project: hỏi đáp trên tài liệu"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/022-embeddings
  - tracks/llm/core/L2-mid/023-semantic-search
  - tracks/llm/core/L2-mid/024-chunking
  - tracks/llm/core/L2-mid/025-rag-citations
  - tracks/llm/core/L2-mid/026-hybrid-search-rerank
status: verified
scene3d: null
sources:
  - https://github.com/pgvector/pgvector
  - https://docs.ollama.com/api/chat  # mô hình cục bộ dùng để chấm thử
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép chia đoạn, embedding, pgvector và prompt có trích dẫn thành một công cụ chạy được.
2. Chỉ embedding lại những đoạn đã đổi.
3. Đánh giá riêng bước tìm và bước trả lời bằng cùng một bộ câu hỏi.
4. Đọc bảng lỗi và chỉ ra lỗi thuộc bước nào.

# Giải thích

Bài này không thêm kỹ thuật mới. Nó ghép những gì đã học từ bài 022 tới 026, và thêm hai thứ một công cụ thật cần: cập nhật khi tài liệu đổi, và một bộ đánh giá chạy lại được.

```text
docs/*.md → chunks → embedder → bảng pgvector          (khi tài liệu đổi)
câu hỏi → embedder → 3 đoạn gần nhất → prompt → mô hình → kiểm tra trích dẫn
```

| File | Việc | Bài |
|---|---|---|
| `chunks.py` | mỗi mục `##` một đoạn, kèm tiêu đề | 024 |
| `embedders.py` | `E5Embedder` (model thật) và `RecordedEmbedder` (phát lại vector đã ghi) | 022 |
| `store.py` | bảng pgvector, đồng bộ và tìm | 023 |
| `prompt.py` | lời dặn, đánh số tài liệu, kiểm tra trích dẫn | 025 |
| `app.py`, `ask.py` | ghép lại, dòng lệnh | |

Bài 026 cho thấy gộp BM25 có thể làm tệ đi, và reranker tốt thì nặng. Bản đầu chỉ dùng vector; thêm gì sau thì phải thắng trên bộ đánh giá.

# Ví dụ

## Ví dụ mẫu (I Do): sổ tay thư viện lớp học

Ba file trong `docs/` (`borrowing.md`, `rooms.md`, `accounts.md`), 12 mục. Vector được ghi sẵn trong `vectors.json` bằng `record_vectors.py`.

### Đồng bộ

Embedding là việc tốn nhất khi nạp. `sync` lưu mã băm của mỗi đoạn, chỉ tính lại đoạn mới hoặc đã sửa, và xóa đoạn không còn trong file. Cả đợt ghi nằm trong một giao dịch.

```python
class Store:
    def __init__(self, conn, table="chunks"):
        self.conn, self.table = conn, table
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute(f"""
            CREATE TABLE IF NOT EXISTS {table} (
                source TEXT PRIMARY KEY,
                content TEXT NOT NULL,
                digest TEXT NOT NULL,
                embedding VECTOR(384) NOT NULL
            )
        """)

    def sync(self, chunks, embedder):
        """Make the table match `chunks`, embedding only new or changed ones. Returns (embedded, removed)."""
        known = dict(self.conn.execute(f"SELECT source, digest FROM {self.table}").fetchall())
        changed = [c for c in chunks if known.get(c.source) != digest(c.text)]
        removed = sorted(set(known) - {c.source for c in chunks})
        vectors = embedder.passages([c.text for c in changed]) if changed else []
        with self.conn.transaction():
            for chunk, vector in zip(changed, vectors, strict=True):
                self.conn.execute(
                    f"""INSERT INTO {self.table} VALUES (%s, %s, %s, %s)
                        ON CONFLICT (source) DO UPDATE
                        SET content = EXCLUDED.content, digest = EXCLUDED.digest, embedding = EXCLUDED.embedding""",
                    (chunk.source, chunk.text, digest(chunk.text), literal(vector)),
                )
            for source in removed:
                self.conn.execute(f"DELETE FROM {self.table} WHERE source = %s", (source,))
        return len(changed), len(removed)

    def search(self, vector, k=3):
        """[(source, content)], nearest first."""
        return self.conn.execute(
            f"SELECT source, content FROM {self.table} ORDER BY embedding <=> %s::vector LIMIT %s",
            (literal(vector), k),
        ).fetchall()
```

`reindex_demo.py`:

```python
import psycopg

from chunks import Chunk, load_chunks
from embedders import RecordedEmbedder
from store import Store

embedder = RecordedEmbedder()
chunks = load_chunks("docs")
new_rule = "Thư viện lớp học > Gia hạn\nBạn được gia hạn hai lần, mỗi lần thêm 7 ngày."
edited = [Chunk(c.source, new_rule) if c.source == "borrowing.md#Gia hạn" else c for c in chunks]

with psycopg.connect(autocommit=True) as conn:
    store = Store(conn, "reindex")
    print("lần đầu (nạp, xóa):", store.sync(chunks, embedder))
    print("chạy lại:", store.sync(chunks, embedder))
    print("sửa một mục:", store.sync(edited, embedder))
    print("xóa mục cuối:", store.sync(edited[:-1], embedder))
```

```
lần đầu (nạp, xóa): (12, 0)
chạy lại: (0, 0)
sửa một mục: (1, 0)
xóa mục cuối: (0, 1)
```

Ba số đầu nên khớp dự đoán của bạn trước khi đọc tiếp: 12 đoạn mới, rồi 0, rồi đúng 1.

### Hỏi

```python
class Assistant:
    def __init__(self, store, embedder, client, k=3):
        self.store, self.embedder, self.client, self.k = store, embedder, client, k

    def ask(self, question):
        hits = self.store.search(self.embedder.query(question), self.k)
        response = self.client.messages.create(
            model=MODEL,
            max_tokens=500,
            system=SYSTEM,
            messages=[{"role": "user", "content": build_user(question, hits)}],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        return text, cited_sources(text, hits)
```

`Assistant` nhận kho, bộ embedding và client từ bên ngoài. Nhờ vậy `demo.py` đưa vào vector đã ghi và server giả `fake_claude.py`:

```
Hỏi: Trả trễ bị phạt bao nhiêu?
Đáp: Mỗi cuốn trả muộn bị tính 2.000 đồng một ngày [1].
Nguồn: ['borrowing.md#Trả muộn']
Hỏi: Wifi thư viện mật khẩu là gì?
Đáp: Không đủ thông tin trong tài liệu.
Nguồn: []
```

Hai câu trả lời này **viết sẵn** trong `demo.py`; phần thật là việc tìm đoạn và đổi `[1]` thành tên nguồn.

`ask.py` là bản dùng thật: `python ask.py <thư mục .md> "<câu hỏi>"`, cần PostgreSQL, `sentence-transformers` và khóa API trả phí. Trong `run.sh`, hàm `ask_folder` của nó được chạy với bộ embedding phát lại và server giả; lệnh với model và API thật chưa được chạy khi viết bài.

### Đánh giá bước tìm

`eval_set.py` có 16 câu: 12 câu kèm nguồn đúng và một mẩu đáp án, 4 câu tài liệu không nói tới.

```
k=1: tìm đúng nguồn 11/12
k=3: tìm đúng nguồn 11/12
   trượt: Muốn giữ sách thêm thì được bao lâu?
k=5: tìm đúng nguồn 12/12
```

`eval_retrieval.py` in ra bảng trên. Với 3 đoạn, câu "giữ sách thêm" không tìm được mục "Gia hạn": người hỏi không dùng chữ "gia hạn", và mục "Mượn sách" nói về thời hạn nên gần hơn. Lấy 5 đoạn thì đủ, đổi lại prompt dài hơn.

### Đánh giá câu trả lời

`record_answers.py` cho `llama3.1:8b` trả lời cả 16 câu với đúng prompt của công cụ. `eval_answers.py` chấm bản ghi trong `answers.json`:

```python
def grade(answer, hits, source, fact):
    try:
        cited = cited_sources(answer, hits)
    except ValueError:
        return "bad_citation"
    if source is None:
        return "correct" if answer.strip() == REFUSAL else "fabricated"
    if answer.strip() == REFUSAL:
        return "false_refusal"
    return "correct" if fact in answer and source in cited else "wrong_answer"
```

```
bad_citation: Mượn được nhiều nhất mấy quyển?
    Mỗi thành viên được mượn tối đa 5 cuốn cùng lúc.
bad_citation: Sách nhãn đỏ có mang về nhà được không?
    Không, sách nhãn đỏ chỉ được đọc tại chỗ. (1)
wrong_answer: Muốn giữ sách thêm thì được bao lâu?
    Thời hạn mượn là 14 ngày [3].
false_refusal: Nhóm mười người có vào phòng được không?
    Không đủ thông tin trong tài liệu.
false_refusal: Chủ nhật tới học được không?
    Không đủ thông tin trong tài liệu.
wrong_answer: Mang trà sữa vào phòng được chứ?
    Được, vì chỉ cấm "ăn" trong phòng, không có thông tin nào nói về việc uống trà sữa. [1]
mô hình llama3.1:8b, ghi ngày 2026-12-23
  correct: 10/16
  bad_citation: 2/16
  wrong_answer: 2/16
  false_refusal: 2/16
```

Năm nhãn: `correct` là đúng ý và trích đúng nguồn; `wrong_answer` là trả lời sai hoặc trích sai nguồn; `false_refusal` là từ chối dù tài liệu có đáp án; `bad_citation` là thiếu số nguồn hoặc ghi sai dạng; `fabricated` là trả lời một câu tài liệu không nói tới.

10 trên 16 câu được chấm `correct`. Đọc từng lỗi và gán cho một bước:

| Lỗi | Bước hỏng | Hướng sửa để thử |
|---|---|---|
| "giữ sách thêm": trả lời "14 ngày [3]" | tìm (thiếu mục "Gia hạn") | tăng `k`, hoặc rerank |
| "mười người", "Chủ nhật": từ chối dù đoạn đúng đứng đầu | sinh | đổi lời dặn, đổi mô hình |
| "trà sữa": "Được" dù quy định nước uống phải có nắp | sinh | đổi mô hình; đưa câu này vào bộ kiểm tra thường xuyên |
| hai câu đúng ý nhưng thiếu `[n]` hoặc ghi `(1)` | định dạng | bị `cited_sources` chặn; dặn rõ hơn hoặc dùng Citations API |

Câu đầu tiên đáng nhớ: trích dẫn hợp lệ, con số có trong tài liệu, mà **sai**. Cả 4 câu ngoài phạm vi đều được từ chối đúng.

Chấm bằng code so chuỗi nên thô: câu đúng ý dùng chữ khác sẽ bị chấm sai. Bài 032 đưa thêm người chấm bằng mô hình.

## Cùng làm (We Do): in câu trả lời

```python
def format_reply(text, sources):
    return "\n".join([____, *(f" - {s}" for s in ____)])
```

Gợi ý: dòng đầu là câu trả lời, mỗi nguồn một dòng.

Đáp án: `text` và `sources`.

## Tự làm (You Do)

1. `recall_by_file(cases, found)`: recall của bước tìm, tách theo từng file, để biết tài liệu nào khó tìm.
2. `regressions(before, after)`: câu nào trước đúng mà sau một thay đổi không còn đúng.
3. Sửa một điều (`k = 5`, lời dặn, hoặc chia đoạn), ghi lại câu trả lời bằng `record_answers.py` và so bằng `regressions`.

Lời giải bài 1 và 2 (`exercises.py`, kiểm tra bằng `test_app.py`):

```python
"""Solutions for the You Do exercises."""


def format_reply(text, sources):
    """The answer followed by one " - source" line each."""
    return "\n".join([text, *(f" - {s}" for s in sources)])


def recall_by_file(cases, found):
    """{file: (hits, total)} from [(expected source)] and the list of retrieved sources per case."""
    result = {}
    for expected, sources in zip(cases, found, strict=True):
        file = expected.split("#")[0]
        hits, total = result.get(file, (0, 0))
        result[file] = (hits + (expected in sources), total + 1)
    return result


def regressions(before, after):
    """Questions graded "correct" before and not after."""
    return [q for q, grade in before.items() if grade == "correct" and after.get(q) != "correct"]
```

# Lỗi hay gặp

**Sửa tài liệu mà không đồng bộ.** File đã đổi, bảng vẫn giữ bản cũ, và công cụ trả lời theo bản cũ, có trích dẫn đàng hoàng:

`misconception_stale.py`:

```python
import shutil
import tempfile
from pathlib import Path

import psycopg

from chunks import load_chunks
from embedders import RecordedEmbedder
from store import Store

folder = Path(tempfile.mkdtemp())
shutil.copytree("docs", folder, dirs_exist_ok=True)

with psycopg.connect(autocommit=True) as conn:
    store = Store(conn, "stale")
    store.sync(load_chunks(folder), RecordedEmbedder())

    path = folder / "borrowing.md"
    path.write_text(path.read_text(encoding="utf-8").replace("gia hạn một lần", "gia hạn hai lần"), encoding="utf-8")

    on_disk = next(c.text for c in load_chunks(folder) if c.source == "borrowing.md#Gia hạn")
    stored = conn.execute("SELECT content FROM stale WHERE source = %s", ("borrowing.md#Gia hạn",)).fetchone()[0]
    print("trong file:", on_disk.split("\n")[1][:30])
    print("trong bảng:", stored.split("\n")[1][:30])
```

```
trong file: Bạn được gia hạn hai lần, thêm
trong bảng: Bạn được gia hạn một lần, thêm
```

Chạy `sync` mỗi khi tài liệu đổi (hoặc trước mỗi lần hỏi, như `ask_folder`: đoạn không đổi thì không tốn gì).

**Dùng bộ embedding phát lại cho câu hỏi mới.**

`broken_unrecorded.py`:

```python
import sys

from embedders import RecordedEmbedder

sys.tracebacklimit = 0
RecordedEmbedder().query("Thư viện có điều hòa không?")
```

```
KeyError: 'query: Thư viện có điều hòa không?'
```

`RecordedEmbedder` chỉ để chạy bài và test. Câu hỏi thật cần `E5Embedder`, và phải là **cùng model** đã tạo bảng (bài 022).

**Chỉ chấm câu trả lời cuối.** Không tách bước tìm thì bạn sẽ sửa lời dặn cho một lỗi mà thật ra đoạn đúng chưa bao giờ được gửi đi.

**Chỉnh lời dặn cho tới khi 16 câu đều đúng.** Khi đó bộ đánh giá đo trí nhớ của lời dặn về 16 câu. Giữ vài câu không nhìn tới khi chỉnh.

# Tóm tắt

- Công cụ RAG gồm hai luồng: nạp tài liệu và trả lời.
- Đồng bộ bằng mã băm; ghi trong một giao dịch.
- Đo riêng bước tìm (đúng nguồn trong top-k) và bước trả lời.
- Trích dẫn hợp lệ không bảo đảm đúng; từ chối đúng cũng có giá là từ chối nhầm.

Bài tiếp theo: `028-tool-calling`, cho mô hình gọi hàm của bạn.
