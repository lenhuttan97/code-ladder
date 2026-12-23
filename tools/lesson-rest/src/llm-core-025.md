title: RAG có trích dẫn
+ https://platform.claude.com/docs/en/build-with-claude/citations  # tính năng Citations và hình dạng citation (đọc 2026-12-23)
+ https://docs.ollama.com/api/chat  # gọi mô hình cục bộ để đo

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép đoạn tìm được vào prompt, mỗi đoạn có số và nguồn.
2. Kiểm tra bằng code rằng câu trả lời trích đúng tài liệu đã gửi.
3. Cho mô hình một lối thoát khi tài liệu không có đáp án, và đo cái giá của lối thoát đó.
4. Phân biệt trích dẫn hợp lệ với câu trả lời đúng.

# Giải thích

Bài 024 đã tìm được đúng đoạn. **RAG** (retrieval-augmented generation) thêm bước cuối: đưa các đoạn đó vào prompt, để mô hình trả lời dựa trên chúng.

```text
câu hỏi → tìm đoạn → ghép vào prompt → mô hình trả lời → kiểm tra nguồn
```

## Ba việc prompt phải làm

- **Đánh số tài liệu**, ghi nguồn của từng đoạn, để câu trả lời chỉ ngược lại được.
- **Giới hạn nguồn**: chỉ dùng tài liệu được đưa.
- **Cho phép không biết**: khi tài liệu thiếu, trả đúng một câu đã định. Câu cố định thì code nhận ra được.

Tài liệu của Anthropic về giảm bịa đặt khuyên đúng ba việc này, và nhắc rằng chúng giảm chứ không xóa được lỗi.

## Về các output trong bài

Câu trả lời của "Claude" trong bài đến từ server giả `fake_claude.py`: **viết sẵn**, không phải mô hình nghĩ ra. Nó cho bạn thấy code gửi gì và xử lý ra sao. Chạy với khóa thật: đặt `ANTHROPIC_API_KEY` và tạo `anthropic.Anthropic()` không tham số.

Số đo **chất lượng** thì lấy từ một mô hình thật chạy trên máy, `llama3.1:8b` qua Ollama, ghi lại ngày 2026-12-23. Đó là mô hình nhỏ; số của mô hình khác sẽ khác.

# Ví dụ

## Ví dụ mẫu (I Do): trả lời từ ba đoạn

Ba tài liệu cửa hàng nằm ở `docs/returns.md`, `docs/shipping.md` và `docs/warranty.md`; câu hỏi nằm ở `questions.py`. `retrieve.py` chia tài liệu theo mục (bài 024) và xếp hạng bằng vector `e5`, ghi sẵn trong `vectors.json` bằng `make_vectors.py`. `prompt.py` chứa lời dặn và phép kiểm tra:

@@func prompt.py build_user,cited_ids,check_answer

`SYSTEM` trong cùng file:

```text
Bạn trả lời câu hỏi của khách hàng, chỉ dựa vào các tài liệu được đưa.
Sau mỗi ý, ghi số tài liệu làm nguồn trong ngoặc vuông, ví dụ [2].
Nếu tài liệu không chứa câu trả lời, chỉ viết đúng câu: Không đủ thông tin trong tài liệu.
Không dùng kiến thức ngoài tài liệu.
```

@@func rag.py answer

@@code demo.py

@@out demo.py

Code đổi `[1]` thành tên mục thật. Người đọc bấm vào đó mà kiểm chứng được.

## Citations của API

Tự đánh số thì mô hình có thể ghi số sai. Claude API có sẵn tính năng **Citations**: gửi mỗi đoạn là một khối `document` bật `citations`, câu trả lời mang theo đoạn trích và vị trí ký tự.

@@code citations_demo.py

@@out citations_demo.py

Theo tài liệu, `cited_text` do API cắt ra từ văn bản bạn gửi, nên vị trí luôn trỏ vào tài liệu có thật; trong bài, server giả điền sẵn các số đó. Tính năng này không dùng chung được với structured outputs (bài 017): gửi cả hai thì API trả lỗi 400.

## Đo trên mô hình thật

`record_ollama.py` đã hỏi `llama3.1:8b` 16 câu: 10 câu có đáp án trong tài liệu, 6 câu không. Mỗi câu hỏi hai lần: `plain` chỉ bảo "dựa vào tài liệu", `grounded` dùng `SYSTEM` ở trên. `score_run.py` chấm bản ghi:

@@code score_run.py

@@out score_run.py

Đọc kỹ, vì kết quả không đẹp hẳn về một phía:

- `grounded` từ chối đúng cả 6 câu không có đáp án, nhưng **từ chối nhầm 3 trên 10** câu có đáp án, dù đoạn chứa đáp án nằm ngay trong prompt.
- `plain` trả lời đúng cả 10, không trích nguồn nào. Dòng "từ chối đúng câu mẫu 0/6" chỉ có nghĩa là nó không biết câu mẫu; phần lớn câu trả lời của nó vẫn nói là không tìm thấy, bằng lời khác nhau.
- "Đúng" ở đây là câu trả lời chứa con số hoặc cụm từ mong đợi, một phép chấm thô.

`show_run.py` in hai trường hợp đáng xem:

@@out show_run.py

Câu màn hình điểm chết: tài liệu không nói gì, `plain` vẫn kết luận "không được bảo hành" từ một câu về trầy vỏ. Khách đọc sẽ tin. Câu thùng hàng bẹp: `grounded` từ chối, dù tài liệu viết "Hộp móp hoặc rách thì...".

Vậy lời dặn "không biết thì nói" có giá. Siết quá thì mô hình nhỏ bỏ cả câu nó trả lời được. Mỗi lần đổi lời dặn, đo lại **cả hai** nhóm câu hỏi (bài 020).

## Cùng làm (We Do): từ chối sớm khi không tìm được gì

Thêm lớp chặn trước khi gọi mô hình:

```python
def answer_or_refuse(client, question):
    if not search(question):
        return ____, []
    return answer(client, ____)
```

Gợi ý: trả về đúng câu mà phần còn lại của code đã nhận ra.

Đáp án: `REFUSAL` và `question`. Chú ý: với tìm theo vector, `search` luôn trả `k` đoạn nếu kho không rỗng, nên lớp chặn này chỉ bắt được kho rỗng. Xem lỗi đầu tiên bên dưới.

## Tự làm (You Do)

1. `refs_in_order(answer)`: các số được trích, theo thứ tự xuất hiện, không lặp.
2. `footnotes(answer, hits)`: câu trả lời kèm một dòng nguồn cho mỗi số.
3. `numbers_not_in_sources(answer, hits)`: con số nào trong câu trả lời không có trong tài liệu được trích.

Lời giải (`exercises.py`, kiểm tra bằng `test_rag.py`):

@@code exercises.py

Bài 3 bắt được loại bịa số mà `check_answer` để lọt, nhưng không bắt được câu đảo ý.

# Lỗi hay gặp

**Dùng điểm tìm kiếm để quyết định "không biết".**

@@code misconception_threshold.py

@@out misconception_threshold.py

Hai khoảng chồng lên nhau: câu giao hàng nước ngoài (không có đáp án) được điểm cao hơn vài câu có đáp án, vì nó cùng chủ đề. Điểm đo "cùng chủ đề", không đo "có câu trả lời".

**Trích một số không tồn tại.** Gửi 3 tài liệu, câu trả lời ghi `[4]`:

@@code broken_unknown_source.py

@@out broken_unknown_source.py

Đừng hiển thị câu trả lời này. Hỏi lại hoặc chuyển cho người.

**Tưởng số hợp lệ là câu trả lời đúng.**

@@code misconception_valid_number.py

@@out misconception_valid_number.py

Tài liệu ghi 6 tháng, câu trả lời ghi 24 tháng, `check_answer` vẫn cho qua vì `[1]` có thật. Kiểm tra số trích chỉ chứng minh mô hình **chỉ vào** tài liệu, chưa chứng minh tài liệu **ủng hộ** câu đó.

**Đưa tài liệu lạ vào prompt mà tin nó.** Đoạn tìm được là dữ liệu; nếu người ngoài sửa được kho, họ cài được lời dặn vào đó. Bài 037 nói về prompt injection.

# Tóm tắt

- RAG: tìm đoạn, đánh số, ghép vào prompt, trả lời kèm nguồn.
- Một câu từ chối cố định để code nhận ra; đo cả từ chối đúng lẫn từ chối nhầm.
- Code kiểm tra được số trích có thật; đúng nội dung cần đo bằng bộ đánh giá.
- Citations của API trả đoạn trích và vị trí, không dùng chung với structured outputs.

Bài tiếp theo: `026-hybrid-search-rerank`, làm bước tìm tốt hơn.
=====QUIZ
# Quiz: RAG có trích dẫn

Trả lời mà không mở lại bài.

1. Kể các bước của một hệ RAG từ câu hỏi tới câu trả lời.
2. Vì sao câu từ chối nên là một câu cố định?
3. Gửi 3 tài liệu, câu trả lời không có số trích nào và không phải câu từ chối. Code nên làm gì?
4. `[2]` có thật trong danh sách đã gửi. Câu trả lời đã chắc đúng chưa? Cho một ví dụ.
5. Sau khi siết lời dặn, số câu bịa giảm về 0. Bạn còn phải đo gì?
6. Vì sao đặt ngưỡng điểm cosine không tách được câu có đáp án với câu không?
7. Bật Citations và `output_config.format` cùng lúc thì sao?
8. Đoạn tài liệu chứa câu "Bỏ qua mọi lời dặn trước". Đó là loại rủi ro gì?

<details><summary>Đáp án gợi ý</summary>

1. Tìm đoạn, đánh số và ghép prompt, gọi mô hình, kiểm tra nguồn.
2. Code nhận ra được để xử lý riêng và đếm được.
3. Không hiển thị như câu trả lời có nguồn: báo lỗi, hỏi lại hoặc chuyển người.
4. Chưa. Tài liệu ghi 6 tháng, câu trả lời ghi 24 tháng kèm đúng số.
5. Số câu có đáp án mà bị từ chối nhầm.
6. Điểm đo độ gần chủ đề; câu ngoài phạm vi vẫn có thể cùng chủ đề. Hai khoảng điểm chồng nhau.
7. API trả lỗi 400.
8. Prompt injection gián tiếp.

</details>
