title: Lượng hóa và phục vụ mô hình
+ https://huggingface.co/docs/transformers/quantization/overview  # lượng hóa lưu trọng số bằng ít bit hơn; kích thước mô hình 8B theo số bit; các phương pháp (xem ngày 2026-12-23)
+ https://docs.vllm.ai/en/latest/  # các kiểu lượng hóa vLLM hỗ trợ, server tương thích OpenAI
+ https://docs.vllm.ai/en/latest/getting_started/quickstart/  # lệnh vllm serve và curl trong serve.sh

# Mục tiêu

Sau bài này, người học làm được:

1. Lượng hóa một ma trận thành int8 và int4, rồi khôi phục.
2. Đo kích thước và chất lượng ở từng số bit.
3. Ước lượng bộ nhớ cần để phục vụ một mô hình.
4. Nói được vLLM giúp gì và khi nào cần tới nó.

# Giải thích

Bài 019 chạy mô hình cục bộ bằng Ollama, bài 041 chỉnh mô hình. Vấn đề tiếp theo là kích thước: theo tài liệu Transformers, mô hình 8 tỷ tham số cần khoảng 16 GB cho trọng số ở dạng 2 byte mỗi số, khoảng 8 GB ở 8 bit, và 4–5 GB ở 4 bit.

## 1. Lượng hóa là làm tròn có hệ số

**Lượng hóa** (quantization) lưu mỗi trọng số bằng một số nguyên nhỏ cộng một hệ số dùng chung:

```text
scale    = giá trị tuyệt đối lớn nhất / 127      (int8)
integer  = round(w / scale)
w khôi phục = integer × scale
```

Sai số của mỗi số không quá nửa bước `scale`. Số bit càng ít, bước càng thưa.

## 2. Một scale cho bao nhiêu số?

Một scale cho cả ma trận thì một trọng số rất lớn sẽ kéo bước thưa ra, và các số nhỏ bị làm tròn về 0. Vì vậy người ta cho mỗi **hàng** (hoặc mỗi nhóm nhỏ) một scale riêng, tốn thêm một ít byte.

## 3. Phục vụ nhiều người

GPU phải chứa trọng số **và** KV cache của mọi hội thoại đang chạy (bài 049). Giảm kích thước trọng số để lại chỗ cho nhiều hội thoại hơn.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một phút).

## Ví dụ mẫu (I Do): từ tám con số tới cả mô hình

@@func quant.py quantize,dequantize,pack4

Số nguyên nằm đối xứng quanh 0 nên không cần lưu điểm gốc. PyTorch không có kiểu int4 để dùng trực tiếp ở đây, nên `pack4` nhét hai số vào một byte.

@@code demo_numbers.py

@@out demo_numbers.py

Hàng đầu là các số nhỏ. Với một scale riêng, int8 khôi phục gần đúng và int4 vẫn giữ được hình dạng. Dùng chung scale với hàng có số 8.00, int4 biến **cả hàng** thành 0.

Bây giờ lượng hóa một mô hình đã huấn luyện: `TinyGPT` của bài 046 trên ngôn ngữ đồ chơi (`model.py`, `corpus.py`, `trainer.py`), chấm được từng câu nó viết.

@@func quant.py size_in_bytes,quantized_copy

@@code demo_model.py

@@out demo_model.py

Đọc bảng:

- **int8**: loss và tỷ lệ câu đúng không đổi ở hai chữ số, kích thước giảm 3.6 lần. Không phải 4 lần, vì các vector (bias, LayerNorm) vẫn là float32 và mỗi scale tốn 4 byte.
- **int4 và int3**: loss nhích nhẹ, câu vẫn đúng.
- **int2**: chất lượng sụp. Mỗi số chỉ còn ba giá trị.
- Ở int2, một scale mỗi hàng cho 0.24, một scale chung cho 0.00.

Mô hình đồ chơi làm một việc rất dễ nên chịu được ít bit. Với mô hình thật, ngưỡng khác và phải đo bằng **bộ eval của bạn**.

Bài này chỉ làm tròn trọng số rồi tính bằng float32, nên đo được dung lượng lưu và chất lượng, **không** đo tốc độ. Thư viện thật (bitsandbytes, GPTQ, AWQ, GGUF, …) có kernel tính trực tiếp trên số đã lượng hóa và cách chọn scale tốt hơn.

## Phục vụ bằng vLLM

**vLLM** là máy phục vụ mã nguồn mở: continuous batching và quản lý KV cache (bài 049), mở API tương thích OpenAI, và đọc được nhiều kiểu checkpoint đã lượng hóa. `serve.sh` theo trang quickstart. Nó cần GPU và **chưa được chạy** cho bài này.

@@code serve.sh

Một người dùng trên máy cá nhân: Ollama là đủ. Nhiều người cùng lúc trên GPU riêng: xét vLLM. Chưa chắc cần tự vận hành: dùng API của nhà cung cấp.

## Cùng làm (We Do): tám số nguyên 8 bit

Lượng hóa `w = [0.9, -0.3]` bằng int8 với một scale:

```text
scale    = ____ / 127  ≈ 0.007087
integers = [round(0.9 / scale), round(-0.3 / scale)] = [____, ____]
khôi phục số thứ hai = ____ × scale ≈ -0.2976
```

Gợi ý: scale lấy theo giá trị tuyệt đối lớn nhất.

Đáp án: `0.9`, `127`, `-42`, `-42`.

## Tự làm (You Do)

1. `weight_gigabytes(parameters, bits)`.
2. `max_conversations(gpu_gigabytes, parameters, bits, cache_gigabytes_each, reserve)`: còn chỗ cho bao nhiêu KV cache.
3. `quantize_asymmetric(values, bits)`: số nguyên không dấu có điểm gốc, cho dữ liệu không đối xứng quanh 0.

Lời giải (`solutions.py`, được test trong `test_quant.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Ép kiểu mà không `clamp`.** 130 thành -126, không báo lỗi. `quantize` chặn trong khoảng trước khi ép.
2. **Để int4 trong tensor int8.** Không tiết kiệm được byte nào; phải đóng gói.
3. **Một scale cho ma trận có số lớn lạc loài.** Hàng số nhỏ mất gần hết độ phân giải.
4. **Tính bộ nhớ chỉ có trọng số.** Cache của nhiều hội thoại có thể lớn hơn phần trọng số bạn vừa tiết kiệm.
5. **Chọn mức lượng hóa theo dung lượng rồi thôi.** Đo lại chất lượng, nhất là với tiếng Việt và với việc cần suy luận nhiều bước.

# Tóm tắt

- Lượng hóa: số nguyên nhỏ nhân hệ số dùng chung.
- int8 gần như không mất; càng ít bit càng phải đo.
- Scale theo hàng hay nhóm nhỏ chống được số lạc loài.
- Bộ nhớ phục vụ gồm trọng số cộng KV cache.
- vLLM cho nhiều người dùng trên GPU riêng; Ollama cho một máy.

Bài tiếp theo: `043-mini-project-production`, ghép thành một trợ lý chạy thật.
=====QUIZ
# Quiz: lượng hóa và phục vụ

Trả lời mà không mở lại bài.

1. Một số int8 được khôi phục thành số thực thế nào?
2. Mô hình 8 tỷ tham số ở 4 bit cần khoảng bao nhiêu GB cho trọng số?
3. Vì sao dùng scale theo hàng?
4. Vì sao int4 không làm mô hình nhỏ đúng 8 lần so với float32?
5. `torch.tensor(130).to(torch.int8)` cho gì? Phòng thế nào?
6. GPU còn trống 2 GB sau trọng số, mỗi cache 0.5 GB. Tối đa mấy hội thoại, nếu không chừa dự phòng?
7. Bạn lượng hóa xong và loss gần như không đổi. Còn phải kiểm gì?
8. Khi nào không cần vLLM?

<details><summary>Đáp án gợi ý</summary>

1. `integer × scale`.
2. Khoảng 4 GB (8 tỷ × 0.5 byte); tài liệu ghi 4–5 GB.
3. Để một số lớn ở hàng này không làm hàng khác mất độ phân giải.
4. Còn scale, và các tensor giữ nguyên float.
5. Tràn (ra số âm); `clamp` trước khi ép. Sai thường gặp: nghĩ nó dừng ở 127.
6. 4.
7. Bộ eval của việc thật: đúng sai, tiếng Việt, câu dài, gọi công cụ.
8. Một người dùng trên một máy, hoặc dùng API của nhà cung cấp.

</details>
