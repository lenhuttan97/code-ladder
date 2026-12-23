title: Chi phí và độ trễ: prompt caching và batch
+ https://platform.claude.com/docs/en/build-with-claude/prompt-caching  # thứ tự tiền tố, ngưỡng tối thiểu, thời hạn, usage (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/batch-processing  # Message Batches, custom_id, loại kết quả (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá ghi, đọc cache và batch (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Sắp prompt để phần tĩnh được cache, và kiểm tra cache bằng `usage`.
2. Tính chi phí có ghi, đọc cache và giảm giá batch.
3. Gửi một batch, chờ, ghép kết quả theo `custom_id`.
4. Chứng minh tiết kiệm bằng số đo, không bằng cảm giác.

# Giải thích

Bài `015-tokens-and-cost` tính tiền theo token, bài `038-llm-observability` đo trên hệ thống chạy thật. Bài này hạ hai con số đó.

## Prompt caching

API xử lý prompt theo thứ tự `tools` → `system` → `messages`. Bạn đặt `cache_control` ở cuối phần giống nhau giữa các yêu cầu. Lần đầu **ghi** cache, lần sau cùng **tiền tố** thì **đọc**.

- Tiền tố phải giống **từng byte**. Đổi một ký tự ở trước là mất.
- Ghi cache 5 phút giá 1,25 lần giá vào; 1 giờ giá 2 lần. Đọc rẻ hơn nhiều: 0,05 lần với Sonnet 5.6, 0,1 lần với Haiku 5.5.
- Có ngưỡng tối thiểu: 512 token với Haiku 5.5, Sonnet 5.6, Opus 5.6. Ngắn hơn thì **không cache và không báo lỗi**.
- Entry chỉ dùng được sau khi yêu cầu đầu đã bắt đầu trả lời, nên đừng bắn song song khi cache còn trống.
- Xác nhận bằng `cache_creation_input_tokens` và `cache_read_input_tokens`.

## Message Batches

Việc không cần trả lời ngay (chấm eval, phân loại hàng loạt) gửi theo lô: giá bằng **50%**. Phần lớn xong dưới 1 giờ, hạn chót 24 giờ. Mỗi yêu cầu có `custom_id` (chữ, số, `_`, `-`, tối đa 64 ký tự). Kết quả **không theo thứ tự** và có bốn loại: `succeeded`, `errored`, `canceled`, `expired`. Dữ liệu được giữ tới 29 ngày, nên không hợp với yêu cầu không lưu dữ liệu.

## Thứ tự nên thử

Cắt token thừa (bài `034-context-engineering`), bật cache, chuyển việc không gấp sang batch. Sau đó mới đổi model hay giảm effort (bài `018-choosing-a-model`), và phải chạy lại đánh giá.

## Số trong bài từ đâu

- Cache và batch chạy bằng `anthropic` SDK thật với **server giả** `fake_claude.py`. `cachesim.py` **mô phỏng** luật trong tài liệu; token là ước lượng 4 ký tự một token. Nó cho thấy code đúng, không phải hóa đơn thật.
- Độ trễ là **đo thật** trên `llama3.1:8b` qua Ollama, chạy CPU. Ollama cũng dùng lại phần đầu đã xử lý, nhưng đó là cơ chế của máy cục bộ; thời gian trên Claude API sẽ khác.

# Ví dụ

## Ví dụ mẫu (I Do): ba câu hỏi, một bản quy định

`policy.py` tạo bản quy định dài dùng chung:

@@code policy.py

`caching_demo.py` thử ba cách:

@@code caching_demo.py

`cost.py`:

@@code cost.py

@@out caching_demo.py

- Có cache: trả phí ghi một lần, hai lượt sau chỉ đọc. Tổng giảm khoảng 40%, vì token **ra** vẫn giữ nguyên giá.
- Chèn giờ lên đầu: mỗi lượt đều ghi, **đắt hơn không cache**.

## Cùng nguyên tắc, đo độ trễ thật

@@func record.py ask

@@out latency_report.py

Phần tĩnh đứng đầu: từ lượt 2 còn vài giây. Giờ đứng đầu: lượt nào cũng xử lý lại cả prompt. `record.py` ghi `latency.json`, `latency_report.py` in bảng trên. Chạy `python3 record.py` để đo lại trên máy bạn.

## Batch

`batch_demo.py`:

@@code batch_demo.py

@@out batch_demo.py

`ticket-3` cố ý để trống nên lỗi; hai yêu cầu kia không bị ảnh hưởng. Server giả nằm trong `batch_server.py`.

## Cùng làm (We Do): tính chi phí

```python
total = (usage["input_tokens"] * fresh
         + usage.get("cache_creation_input_tokens", 0) * ____
         + usage.get("cache_read_input_tokens", 0) * ____) / 1_000_000
return total * BATCH_DISCOUNT if ____ else total
```

Gợi ý: ba loại token vào có ba giá. (Token ra lược đi cho gọn.)

Đáp án: `write`, `read`, `batch`.

## Tự làm (You Do)

1. `reads_to_break_even(write, read)`: bao nhiêu lượt đọc thì cache bắt đầu rẻ hơn.
2. `split_batches(requests, max_count)`: chia lô.
3. `retry_ids(results)`: id nên gửi lại.
4. `hit_rate(usages)`: tỉ lệ token vào được đọc từ cache.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Tiền tố quá ngắn.**

@@code misconception_short.py

@@out misconception_short.py

Không lỗi, không tiết kiệm. Sửa: đọc `usage`, đừng tin là đã cache.

**Tưởng cache luôn rẻ hơn.**

@@code misconception_write.py

@@out misconception_write.py

Prompt chỉ dùng một lần mà bật cache thì tốn thêm phí ghi.

**`custom_id` có dấu hoặc khoảng trắng.**

@@code broken_batch_id.py

@@out broken_batch_id.py

Ở đây server giả trả lỗi theo mẫu trong tài liệu. Sửa: dùng id của hệ thống, như `ticket-7`.

# Tóm tắt

- Tĩnh đứng trước, thay đổi đứng sau.
- Đọc `usage` để biết cache có chạy.
- Ghi cache đắt hơn gửi thường; chỉ lãi khi có đọc lại.
- Việc không gấp thì batch; ghép theo `custom_id`.
- So chi phí trước và sau trên cùng bộ yêu cầu, và chạy lại eval.

Bài tiếp theo: `040-multimodal-input`, đưa ảnh và PDF vào mô hình.
=====QUIZ
# Quiz: Chi phí và độ trễ

Trả lời mà không mở lại bài.

1. Ba phần của prompt được xử lý theo thứ tự nào?
2. Vì sao giờ hiện tại đặt đầu `system` làm hỏng cache?
3. Làm sao biết một yêu cầu đã đọc cache?
4. Prefix 300 token có `cache_control` thì sao?
5. Ghi cache 5 phút đắt hơn gửi thường bao nhiêu lần?
6. Batch giảm giá bao nhiêu, hạn xử lý bao lâu?
7. Vì sao phải ghép kết quả batch theo `custom_id`?
8. Việc nào không nên đưa vào batch?

<details><summary>Đáp án gợi ý</summary>

1. `tools`, `system`, `messages`.
2. Tiền tố đổi mỗi lần nên không khớp entry cũ.
3. `cache_read_input_tokens` lớn hơn 0.
4. Không cache, không báo lỗi.
5. 1,25 lần.
6. 50%; tối đa 24 giờ.
7. Thứ tự trả về không được bảo đảm.
8. Việc người dùng đang chờ trả lời.

</details>
