title: Chạy mô hình cục bộ bằng Ollama
+ https://docs.ollama.com/api/chat  # trường của /api/chat, stream mặc định bật (đọc 2026-12-23)
+ https://docs.ollama.com/faq  # ollama ps, keep_alive, địa chỉ lắng nghe (đọc 2026-12-23)
+ https://docs.ollama.com/context-length  # context mặc định phụ thuộc VRAM (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Tải một mô hình mở và gọi nó từ dòng lệnh, rồi từ Python.
2. Đọc response thường và response stream của `/api/chat`.
3. Đọc `ollama ps` và token/giây để biết máy chịu được tới đâu.
4. Nhận ra lỗi context bị cắt âm thầm và đặt `num_ctx`.

# Giải thích

Bài `018-choosing-a-model` đã so hai mô hình chạy trên máy; bài này chỉ cách tự làm. Bạn đã biết gọi một API mô hình ở `013-call-model-api`; Ollama cũng là một API HTTP, chỉ khác là server nằm trên máy bạn.

## Ollama

**Ollama** tải mô hình mở trọng số về và chạy chúng, kèm một server ở `127.0.0.1:11434`. Dữ liệu không rời máy, không tính tiền theo token. Đổi lại, tốc độ và chất lượng phụ thuộc phần cứng.

Cài theo trang [docs.ollama.com](https://docs.ollama.com/). Vài lệnh:

```bash
ollama pull llama3.1:8b     # tải (khoảng 4,9 GB)
ollama run llama3.1:8b      # trò chuyện trong terminal
ollama list                 # mô hình đã tải
ollama ps                   # mô hình đang nằm trong bộ nhớ
ollama stop llama3.1:8b     # gỡ khỏi bộ nhớ
```

Mặc định server chỉ nghe trên `127.0.0.1`. Đặt `OLLAMA_HOST=0.0.0.0` là mở cho cả mạng, và Ollama không tự hỏi mật khẩu, nên đừng làm vậy trên mạng không tin cậy.

## Bộ nhớ và context

Mô hình phải nằm vừa trong RAM (chạy bằng CPU) hoặc VRAM (chạy bằng GPU). **Cửa sổ ngữ cảnh** lúc chạy là tham số `num_ctx`, không phải con số tối đa trên model card. Theo tài liệu, máy dưới 24 GiB VRAM mặc định 4k token; đầu vào dài hơn bị **cắt** mà không báo lỗi.

## Số trong bài từ đâu

`record.py` chạy thật và ghi `measured.json`; `report.py` đọc lại. Số đúng cho máy và ngày ghi trong file, máy bạn sẽ khác. `live.py` gọi mô hình thật mỗi lần chạy và tự bỏ qua khi không có Ollama. Code chỉ dùng thư viện chuẩn của Python.

# Ví dụ

## Ví dụ mẫu (I Do): một client nhỏ

`ollama.py`:

@@code ollama.py

`live.py`:

@@code live.py

Chạy `python3 live.py`. Câu chữ mỗi lần một khác nên không ghi ở đây. Một lần chạy ngày 2026-12-23, `llama3.1:8b` trả lời rằng Ollama là "một trò chơi trí tuệ dành cho trẻ em": trôi chảy và sai, đúng kiểu bịa ở bài `003-llm-limits`.

Từng quyết định:

- `HTTPError` là lớp con của `URLError`, nên bắt nó trước để đọc được thông báo của server.
- Không có server hay chưa tải mô hình thì chương trình nói rõ việc cần làm, không đổ traceback.
- `stream` mặc định là `true`: mỗi dòng một JSON, dòng cuối (`done`) mang các số đếm.

## Đọc số đo

@@code report.py

@@out report.py

- `100% CPU` và `5.6 GB`: mô hình chiếm chừng đó RAM.
- Khoảng 8 token/giây: câu trả lời 200 token mất chừng 25 giây. Đủ để học, chậm cho nhiều người dùng cùng lúc.
- `CONTEXT 4096` là mặc định đang áp dụng.

`record.py` tạo ra các số đó:

@@func record.py main

## Cùng làm (We Do): ghép stream

```python
def join_stream(parts) -> str:
    return "".join(part["____"]["____"] for part in parts)
```

Gợi ý: xem `live.py` in gì ở mỗi vòng lặp.

Đáp án: `message`, `content`.

## Tự làm (You Do)

1. `pick_model(preferred, installed)`: mô hình đầu tiên trong `preferred` đã có; không có thì `OllamaError`.
2. `join_stream(parts)` như trên.
3. `was_truncated(reply)`: câu trả lời bị cắt vì chạm trần (`done_reason` là `length`).
4. `is_running()`: `True` nếu server trả lời.

Lời giải:

@@code answers.py

`test_answers.py` kiểm tra chúng với một Ollama giả, nên chạy được cả khi không có mô hình.

# Lỗi hay gặp

**Tin rằng mô hình đã đọc hết.**

@@code misconception_context.py

@@out misconception_context.py

Câu lệnh chứa mã bí mật nằm trong `system`, vậy mà mô hình không trả được: phần đầu của hội thoại đã bị bỏ. Sửa: đặt `num_ctx` đủ lớn (tốn thêm bộ nhớ), và so `prompt_eval_count` với số bạn mong đợi.

**Quên rằng stream bật mặc định.**

@@code misconception_stream_default.py

@@out misconception_stream_default.py

Sửa: gửi `"stream": false`, hoặc đọc từng dòng.

**Gọi khi server chưa chạy.**

@@code broken_no_server.py

@@out broken_no_server.py

Sai tên mô hình thì server trả `HTTP 404`, như dòng cuối của `report.py`.

# Tóm tắt

- `ollama pull`, `run`, `ps`; API ở `127.0.0.1:11434`.
- `/api/chat` stream theo dòng, trừ khi `stream: false`.
- Xem RAM, CPU/GPU và token/giây trước khi hứa hẹn tốc độ.
- `num_ctx` nhỏ cắt mất đầu vào mà không báo.
- Không mở server ra mạng khi chưa có lớp bảo vệ.

Bài tiếp theo: `020-first-eval`, đo xem một prompt có thật sự tốt hơn.
=====QUIZ
# Quiz: Ollama

Trả lời mà không mở lại bài.

1. Hai lợi ích và hai cái giá của chạy mô hình cục bộ?
2. Lệnh nào cho biết mô hình đang chạy bằng CPU hay GPU?
3. `/api/chat` không gửi `stream` thì trả về dạng gì?
4. Mô hình quên chỉ dẫn ở đầu cuộc trò chuyện dài. Nghi điều gì đầu tiên?
5. Context 256k trên model card có nghĩa là mỗi request được 256k không?
6. Máy sinh 8 token/giây, câu trả lời 400 token mất khoảng bao lâu?
7. `OLLAMA_HOST=0.0.0.0` nguy hiểm ở đâu?
8. Vì sao `except HTTPError` phải đứng trước `except URLError`?

<details><summary>Đáp án gợi ý</summary>

1. Dữ liệu ở lại máy, không trả theo token; cần phần cứng, chậm hơn và có thể kém hơn.
2. `ollama ps`.
3. Nhiều dòng JSON (NDJSON).
4. Đầu vào vượt `num_ctx` và bị cắt.
5. Không. Lúc chạy dùng `num_ctx`, mặc định nhỏ hơn nhiều.
6. Khoảng 50 giây.
7. Ai trong mạng cũng gọi được, không cần mật khẩu.
8. Lớp con phải bắt trước, không thì nhánh đó không bao giờ chạy.

</details>
