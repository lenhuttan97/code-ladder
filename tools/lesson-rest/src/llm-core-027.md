title: Mini-project: hỏi đáp trên tài liệu
+ https://docs.ollama.com/api/chat  # mô hình cục bộ dùng để chấm thử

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

@@func store.py Store

@@code reindex_demo.py

@@out reindex_demo.py

Ba số đầu nên khớp dự đoán của bạn trước khi đọc tiếp: 12 đoạn mới, rồi 0, rồi đúng 1.

### Hỏi

@@func app.py Assistant

`Assistant` nhận kho, bộ embedding và client từ bên ngoài. Nhờ vậy `demo.py` đưa vào vector đã ghi và server giả `fake_claude.py`:

@@out demo.py

Hai câu trả lời này **viết sẵn** trong `demo.py`; phần thật là việc tìm đoạn và đổi `[1]` thành tên nguồn.

`ask.py` là bản dùng thật: `python ask.py <thư mục .md> "<câu hỏi>"`, cần PostgreSQL, `sentence-transformers` và khóa API trả phí. Trong `run.sh`, hàm `ask_folder` của nó được chạy với bộ embedding phát lại và server giả; lệnh với model và API thật chưa được chạy khi viết bài.

### Đánh giá bước tìm

`eval_set.py` có 16 câu: 12 câu kèm nguồn đúng và một mẩu đáp án, 4 câu tài liệu không nói tới.

@@out eval_retrieval.py

`eval_retrieval.py` in ra bảng trên. Với 3 đoạn, câu "giữ sách thêm" không tìm được mục "Gia hạn": người hỏi không dùng chữ "gia hạn", và mục "Mượn sách" nói về thời hạn nên gần hơn. Lấy 5 đoạn thì đủ, đổi lại prompt dài hơn.

### Đánh giá câu trả lời

`record_answers.py` cho `llama3.1:8b` trả lời cả 16 câu với đúng prompt của công cụ. `eval_answers.py` chấm bản ghi trong `answers.json`:

@@func eval_answers.py grade

@@out eval_answers.py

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

@@code exercises.py

# Lỗi hay gặp

**Sửa tài liệu mà không đồng bộ.** File đã đổi, bảng vẫn giữ bản cũ, và công cụ trả lời theo bản cũ, có trích dẫn đàng hoàng:

@@code misconception_stale.py

@@out misconception_stale.py

Chạy `sync` mỗi khi tài liệu đổi (hoặc trước mỗi lần hỏi, như `ask_folder`: đoạn không đổi thì không tốn gì).

**Dùng bộ embedding phát lại cho câu hỏi mới.**

@@code broken_unrecorded.py

@@out broken_unrecorded.py

`RecordedEmbedder` chỉ để chạy bài và test. Câu hỏi thật cần `E5Embedder`, và phải là **cùng model** đã tạo bảng (bài 022).

**Chỉ chấm câu trả lời cuối.** Không tách bước tìm thì bạn sẽ sửa lời dặn cho một lỗi mà thật ra đoạn đúng chưa bao giờ được gửi đi.

**Chỉnh lời dặn cho tới khi 16 câu đều đúng.** Khi đó bộ đánh giá đo trí nhớ của lời dặn về 16 câu. Giữ vài câu không nhìn tới khi chỉnh.

# Tóm tắt

- Công cụ RAG gồm hai luồng: nạp tài liệu và trả lời.
- Đồng bộ bằng mã băm; ghi trong một giao dịch.
- Đo riêng bước tìm (đúng nguồn trong top-k) và bước trả lời.
- Trích dẫn hợp lệ không bảo đảm đúng; từ chối đúng cũng có giá là từ chối nhầm.

Bài tiếp theo: `028-tool-calling`, cho mô hình gọi hàm của bạn.
=====QUIZ
# Quiz: Mini-project hỏi đáp tài liệu

Trả lời mà không mở lại bài.

1. Kể hai luồng của công cụ và khi nào mỗi luồng chạy.
2. `sync` biết một đoạn đã đổi bằng cách nào?
3. Bạn xóa một file `.md`. Sau `sync`, bảng ra sao? Nếu không `sync` thì sao?
4. Câu trả lời sai nhưng trích đúng số và đoạn có thật. Bạn xem gì trước?
5. recall@3 là 11/12, recall@5 là 12/12. Đổi `k` từ 3 lên 5 được gì và mất gì?
6. Bộ đánh giá vì sao cần câu mà tài liệu không nói tới?
7. Đoạn đúng đứng đầu mà mô hình vẫn từ chối. Lỗi ở bước nào?
8. Sau khi sửa lời dặn, số câu đúng tăng từ 10 lên 11. Còn phải kiểm tra gì?

<details><summary>Đáp án gợi ý</summary>

1. Nạp (chia đoạn, embedding, ghi bảng) khi tài liệu đổi; trả lời (tìm, prompt, mô hình, kiểm tra) mỗi câu hỏi.
2. So mã băm của nội dung với mã băm đã lưu.
3. Đoạn bị xóa. Không sync thì vẫn trả lời theo đoạn cũ.
4. Đoạn đúng có nằm trong những đoạn được gửi không.
5. Tìm thêm được một nguồn; prompt dài hơn, tốn hơn, thêm đoạn gây nhiễu.
6. Để đo việc bịa và từ chối.
7. Bước sinh câu trả lời.
8. Câu nào trước đúng nay sai (regressions), và nhóm câu ngoài phạm vi.

</details>
