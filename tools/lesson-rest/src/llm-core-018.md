title: Chọn mô hình theo số đo
+ https://platform.claude.com/docs/en/models/overview  # danh sách mô hình, giá, độ trễ tương đối (đọc 2026-12-23)
+ https://docs.ollama.com/  # chạy mô hình mở trên máy

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc model card và nêu giấy phép, cỡ, cửa sổ ngữ cảnh, giới hạn.
2. So mô hình đóng với mô hình mở, mô hình nhanh với mô hình suy luận.
3. Đo độ đúng và độ trễ của hai mô hình trên cùng một bộ câu.
4. Chọn mô hình rẻ nhất đạt ngưỡng chất lượng.

# Giải thích

Bài `015-tokens-and-cost` cho thấy cùng khối lượng việc, giá chênh nhau hàng chục lần. Vậy câu hỏi là: mô hình nào **đủ tốt** cho việc này?

## Model card

**Model card** là tài liệu đi kèm một mô hình: nó dùng để làm gì, giới hạn, dữ liệu huấn luyện, kết quả đánh giá, giấy phép. Trên Hugging Face, đó là file `README.md` của kho mô hình. Đọc ít nhất ba thứ trước khi dùng: **giấy phép** (được dùng thương mại không, kèm điều kiện gì), **giới hạn** tác giả tự nêu, và **kết quả đánh giá** đo trên việc gì.

## Đóng và mở

- **Mô hình đóng** (ví dụ Claude): gọi qua API, không tải được trọng số. Ít việc vận hành, trả theo token, dữ liệu đi ra ngoài máy bạn.
- **Mô hình mở trọng số** (ví dụ Llama): tải về chạy. Dữ liệu ở lại máy, nhưng bạn lo phần cứng và cập nhật. "Mở trọng số" không đồng nghĩa với mã nguồn mở: mỗi giấy phép một khác.

**Lượng tử hóa** (quantization) lưu mỗi con số của mô hình bằng ít bit hơn để nhẹ máy, đổi lại có thể giảm chất lượng. `Q4` và `Q2` là cỡ khoảng 4 và 2 bit.

## Nhanh và suy luận

Mô hình suy luận nghĩ trước khi đáp: tốt hơn ở việc nhiều bước, nhưng chậm và tốn token hơn. Nhiều API cho chỉnh mức đó bằng `effort`; giảm `effort` thường đáng thử trước khi đổi mô hình.

## Cách chọn

1. Viết bộ câu kiểm tra từ việc thật.
2. Đặt ngưỡng: đúng bao nhiêu, chậm tối đa bao nhiêu.
3. Chạy các ứng viên, lấy cái rẻ nhất đạt ngưỡng.

## Số trong bài từ đâu

- `results.json`: chạy **thật** trên Ollama, ngày và cấu hình máy ghi trong file. Chỉ 12 câu, một máy, nên đủ để tập cách đo, chưa đủ để xếp hạng hai mô hình.
- Bảng giá Claude: trang chính thức, xem ngày 2026-12-23.
- Điểm trong `choose.py`: **giả định**, không phải đo.

Bài này không gọi API Claude. Đo lại: `python3 measure_models.py` khi Ollama đang chạy và đã có hai mô hình.

# Ví dụ

## Ví dụ mẫu (I Do): đọc card

`model_cards.json` chép các dòng chính từ `ollama show`. `cards.py`:

@@code cards.py

@@out cards.py

Hai mô hình cỡ gần nhau nhưng khác nhiều: giấy phép Apache 2.0 rộng rãi, còn giấy phép Llama có điều kiện riêng phải đọc.

## Đo trên cùng bộ câu

`measure_models.py` hỏi mỗi mô hình 12 tin nhắn khách, với `temperature` 0 để lần chạy sau gần lần trước:

@@func measure_models.py chat,main

`report.py` đọc kết quả:

@@code report.py

@@out report.py

Đọc lỗi sai quan trọng hơn đọc điểm. Cả hai cùng đẩy câu đổi địa chỉ về `other`, nên có lẽ prompt chưa nói rõ đổi địa chỉ thuộc `shipping`: đó là chỗ sửa prompt, không phải chỗ đổi mô hình. Mô hình đúng nhiều hơn trên bộ này cũng chậm hơn; có đáng hay không tùy ngưỡng độ trễ của bạn. Thời gian đo còn phụ thuộc máy đang bận gì, nên chạy lại sẽ ra số khác.

## Chọn

@@code choose.py

@@out choose.py

## Cùng làm (We Do): tính độ đúng

```python
def accuracy(rows: list) -> float:
    return sum(row["____"] == row["____"] for row in rows) / ____(rows)
```

Gợi ý: so câu trả lời với đáp án, rồi chia cho số câu.

Đáp án: `answer`, `expected`, `len`.

## Tự làm (You Do)

1. `confusions(rows)`: đếm từng cặp (đáp án đúng, câu trả lời sai).
2. `allowed_licenses(cards, allowed)`: tên mô hình có giấy phép nằm trong danh sách được phép.
3. `fits_context(cards, tokens)`: mô hình có cửa sổ đủ chứa số token đó.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Kết luận từ vài câu.**

@@code misconception_small_sample.py

@@out misconception_small_sample.py

Chênh lệch chỉ là vài câu, và đổi cách viết nhãn hay prompt có thể đảo thứ tự. Sửa: tăng số câu lấy từ việc thật, và đo lại mỗi khi prompt đổi.

**Chọn chỉ theo giá.**

@@code misconception_price_only.py

@@out misconception_price_only.py

Tiền token rẻ có thể không bù được công sửa sai. Cả tỉ lệ sai 20% lẫn 3 phút đều là giả định để minh họa; hãy thay bằng số bạn đo được.

**Quên trường hợp không mô hình nào đạt.**

@@code broken_no_score.py

@@out broken_no_score.py

Sửa: kiểm tra `None`, rồi cải thiện prompt, hạ yêu cầu, hoặc để người làm.

# Tóm tắt

- Đọc giấy phép, giới hạn và cách đánh giá trong model card.
- Đóng và mở khác nhau ở vận hành, chi phí và nơi dữ liệu đi.
- Đo độ đúng và độ trễ trên bộ câu của chính bạn, đọc từng lỗi sai.
- Chọn cái rẻ nhất đạt ngưỡng.

Bài tiếp theo: `019-ollama-local`, chạy và gọi mô hình trên máy của bạn.
=====QUIZ
# Quiz: Chọn mô hình

Trả lời mà không mở lại bài.

1. Model card cho bạn biết ba điều gì cần đọc trước khi dùng?
2. "Mở trọng số" có bảo đảm dùng thương mại tự do không?
3. Lượng tử hóa đổi gì lấy gì?
4. Khi nào mô hình suy luận đáng tiền hơn mô hình nhanh?
5. Vì sao điểm trên bảng xếp hạng công khai chưa đủ để chọn?
6. Hai mô hình cùng đúng 10/12. Bạn so tiếp bằng gì?
7. Vì sao đọc từng câu sai thay vì chỉ nhìn tổng điểm?
8. 12 câu có đủ để kết luận mô hình A tốt hơn B không?

<details><summary>Đáp án gợi ý</summary>

1. Giấy phép, giới hạn, kết quả đánh giá.
2. Không. Mỗi giấy phép có điều kiện riêng.
3. Ít bộ nhớ và nhanh hơn, đổi lại chất lượng có thể giảm.
4. Việc nhiều bước, sai thì đắt, không cần trả lời ngay.
5. Nó đo việc khác, ngôn ngữ khác, không phải dữ liệu của bạn.
6. Giá, độ trễ, loại lỗi nào nặng hơn.
7. Để thấy kiểu sai và cách sửa prompt hay quy trình.
8. Không. Quá ít; một hai câu đã đổi thứ hạng.

</details>
