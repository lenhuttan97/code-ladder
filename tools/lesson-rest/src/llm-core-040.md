title: Đọc ảnh và tài liệu bằng mô hình đa phương thức
+ https://platform.claude.com/docs/en/build-with-claude/vision  # khối image, định dạng, giới hạn, token theo ô 28x28, hạn chế khi đọc ảnh (xem ngày 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/pdf-support  # khối document, giới hạn trang, mỗi trang được đọc cả chữ lẫn ảnh (xem ngày 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/structured-outputs  # kết hợp ảnh với đầu ra theo schema

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi ảnh và PDF cho mô hình bằng khối nội dung đúng dạng.
2. Ước lượng số token của một ảnh.
3. Lấy dữ liệu từ hóa đơn thành đối tượng có kiểu.
4. Kiểm tra kết quả bằng code và biết khi nào phải cho người xem.

# Giải thích

Bài 017 lấy JSON từ một đoạn chữ. Ảnh chụp hóa đơn hay file PDF cũng làm được như vậy với mô hình **đa phương thức** (multimodal): mô hình nhận cả chữ lẫn hình.

## 1. Khối nội dung

`content` của một tin nhắn có thể là danh sách khối. Ảnh là khối `image`, PDF là khối `document`; dữ liệu đi theo dạng base64, URL, hoặc `file_id` của Files API. Tài liệu khuyên đặt ảnh **trước** câu hỏi.

## 2. Ảnh tốn token

Mô hình chia ảnh thành ô 28×28 pixel, mỗi ô là một token: `ceil(rộng/28) × ceil(cao/28)`. Ảnh quá lớn bị thu nhỏ trước khi đọc. Các mô hình từ Claude 4.7 có mức độ phân giải cao (cạnh dài tối đa 2576 px, 4784 token); các mô hình còn lại dùng mức chuẩn (1568 px, 1568 token).

Vài giới hạn của Claude API (xem lại trang tài liệu trước khi dùng): ảnh JPEG, PNG, GIF hoặc WebP; mỗi ảnh tối đa 10 MB tính sau khi mã hóa base64; tối đa 8000×8000 px.

## 3. PDF

Mỗi trang PDF được trích chữ **và** dựng thành ảnh, nên tốn cả hai loại token. PDF không được đặt mật khẩu, và có giới hạn số trang trong một request.

## 4. Đọc được không có nghĩa là đúng

Tài liệu liệt kê các hạn chế: ảnh mờ, xoay, hoặc rất nhỏ dễ bị đọc sai; đếm vật thể chỉ gần đúng. Một chữ số đọc nhầm trên hóa đơn là sai tiền. Vì vậy kết quả cần được kiểm tra.

# Ví dụ

Cài `pip install -r requirements.txt` rồi `bash run.sh`. **Mọi câu trả lời trong bài đến từ server giả** `fake_claude.py`: nó không nhìn ảnh. Bài cho thấy code gửi gì và xử lý câu trả lời ra sao, không cho thấy mô hình đọc giỏi tới đâu. Muốn thử thật, bỏ `base_url` và đặt biến môi trường `ANTHROPIC_API_KEY`; việc đó tính tiền.

Ảnh hóa đơn mẫu do `make_samples.py` tự vẽ bằng thư viện chuẩn (chữ in hoa, không dấu), nên bài không kèm file nhị phân.

## Ví dụ mẫu (I Do): hóa đơn thành dữ liệu

Khối ảnh:

@@func blocks.py media_type,image_block,visual_tokens

Loại ảnh đọc từ mấy byte đầu, không từ tên file.

@@code demo_request.py

@@out demo_request.py

Hình dạng muốn nhận, request và phần kiểm tra:

@@code receipt.py

Ba quyết định trong đó:

- Mọi trường có thể không đọc được đều cho phép `null`. Bắt buộc phải có số thì mô hình sẽ bịa một số.
- `stop_reason` khác `end_turn` thì không dùng kết quả.
- `problems` kiểm bằng phép cộng, thứ code làm chắc hơn mô hình.

@@code demo_extract.py

@@out demo_extract.py

Câu trả lời thứ hai được viết sẵn với một chữ số sai (25000 thành 28000). Nó đúng schema, nhưng phép cộng không khớp nên bị chuyển cho người.

## Gửi PDF

@@code demo_pdf.py

@@out demo_pdf.py

Chú ý cách lấy chữ: nối **mọi** khối `text`, không lấy `content[0]`. Ở đây câu trả lời nằm trong hai khối.

## Cùng làm (We Do): hai ảnh trong một request

So hóa đơn chụp được với đơn đặt hàng cũng chụp. Điền chỗ trống:

```python
content = [
    {"type": "text", "text": "Ảnh 1: hóa đơn"}, image_block(receipt_image),
    {"type": "text", "text": "Ảnh 2: đơn đặt hàng"}, ____(order_image),
    {"type": "text", "text": "Món nào trong đơn không có trên hóa đơn?"},
]
response = client.messages.create(model=MODEL, max_tokens=500, messages=[{"role": "____", "content": content}])
```

Gợi ý: ghi nhãn trước mỗi ảnh để câu hỏi nhắc tới được.

Đáp án: `image_block`, `user`. Câu hỏi đặt sau cùng.

## Tự làm (You Do)

1. `fits(width, height, tier)`: ảnh có được gửi nguyên cỡ không, với mức `"standard"` hoặc `"high"`.
2. `encoded_size(raw_bytes)`: độ dài chuỗi base64 của một file.
3. `route(receipt, limit)`: trả `"review"` khi có lỗi **hoặc** tổng tiền lớn hơn ngưỡng, ngược lại `"auto"`.

Lời giải (`solutions.py`, được test trong `test_receipt.py`):

@@code solutions.py

# Lỗi hay gặp

@@code broken_bytes.py

@@out broken_bytes.py

`b64encode` trả `bytes`, JSON không chứa được. Thêm `.decode()`.

@@code misconception_checks.py

@@out misconception_checks.py

1. **Phép cộng khớp nghĩa là đọc đúng.** Hai số sai bù nhau vẫn qua. Kiểm tra bằng code bắt được một phần lỗi; việc nhiều tiền vẫn cần người.
2. **Tin phần đuôi file.** `receipt.jpg` thật ra là PNG; khai sai `media_type` là gửi sai. Đọc byte đầu.
3. **So giới hạn với cỡ file.** Base64 to hơn khoảng một phần ba: file 8 MB thành 10.7 MB.
4. **Gửi ảnh thật to cho chắc.** Ảnh bị thu nhỏ mà bạn vẫn tốn thời gian tải. Cắt đúng vùng cần đọc và thu nhỏ trước; nhớ rằng chữ quá bé thì đọc sai.

Hóa đơn thật thường có tên, số điện thoại, địa chỉ. Chỉ gửi phần cần thiết, và đừng ghi ảnh vào log.

# Tóm tắt

- Ảnh là khối `image`, PDF là khối `document`; đặt trước câu hỏi.
- Token ảnh tính theo ô 28×28; ảnh lớn bị thu nhỏ.
- Dùng schema cho phép `null`, kiểm `stop_reason`.
- Kiểm số bằng code; khớp không có nghĩa là đúng.

Bài tiếp theo: `041-finetuning-lora`, khi prompt và ngữ cảnh chưa đủ.
=====QUIZ
# Quiz: ảnh và tài liệu

Trả lời mà không mở lại bài.

1. Khối nào dùng cho ảnh, khối nào cho PDF?
2. Ảnh 560×280 px tốn bao nhiêu token?
3. Vì sao trường `total` nên cho phép `null`?
4. Tổng các món khớp với tổng cộng. Đã đủ để duyệt tự động chưa? Vì sao?
5. File ảnh 9 MB có gửi được không, với giới hạn 10 MB sau base64?
6. Tìm lỗi: `"data": base64.standard_b64encode(image)`.
7. Vì sao PDF tốn token hơn chính đoạn chữ trong nó?
8. Lấy chữ từ câu trả lời thế nào cho an toàn?

<details><summary>Đáp án gợi ý</summary>

1. `image` và `document`.
2. `20 × 10 = 200`.
3. Không đọc được thì để trống, tránh mô hình bịa số.
4. Chưa: hai lỗi có thể bù nhau, và việc rủi ro cao cần người.
5. Không: thành khoảng 12 MB. Sai thường gặp: so 9 với 10.
6. Thiếu `.decode()`; đang là `bytes`.
7. Mỗi trang còn được gửi dưới dạng ảnh.
8. Nối `block.text` của mọi khối có `type == "text"`, sau khi kiểm `stop_reason`.

</details>
