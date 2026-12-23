title: Fine-tuning bằng LoRA
+ https://arxiv.org/abs/2106.09685  # LoRA: đóng băng trọng số gốc, hai ma trận hạng thấp A và B, B khởi tạo bằng 0, gộp lại khi triển khai
+ https://huggingface.co/docs/peft/index  # thư viện PEFT
+ https://huggingface.co/docs/peft/quicktour  # LoraConfig, get_peft_model, save_pretrained chỉ lưu adapter (xem ngày 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Quyết định khi nào nên fine-tune, khi nào dùng prompt hoặc RAG.
2. Viết một lớp LoRA và đóng băng phần còn lại của mô hình.
3. Huấn luyện, gộp và lưu adapter.
4. Đo được mô hình đã quên gì sau khi fine-tune.

# Giải thích

Bài 027 đưa tài liệu vào prompt (RAG), bài 032 chấm mô hình bằng bộ eval. **Fine-tuning** là bước khác hẳn: huấn luyện tiếp để **đổi trọng số**.

## 1. Thử cái rẻ trước

| Vấn đề | Thử trước |
|---|---|
| Thiếu kiến thức riêng hoặc mới | RAG |
| Sai định dạng, sai giọng | prompt rõ hơn, thêm ví dụ, structured output |
| Đã làm hết mà eval vẫn không đạt, và có hàng trăm ví dụ tốt | fine-tune |

Fine-tuning dạy **cách** trả lời tốt hơn là dạy **sự kiện**. Sự kiện đổi thì sửa tài liệu dễ hơn huấn luyện lại.

## 2. LoRA

Fine-tune đầy đủ sửa mọi trọng số: tốn bộ nhớ, và mỗi phiên bản là một bản sao cả mô hình. **LoRA** (low-rank adaptation) giữ nguyên ma trận gốc `W` và học một phần bù nhỏ:

```text
y = W x + (α / r) · B (A x)
W : (ra × vào), đóng băng
A : (r × vào)     B : (ra × r)      r nhỏ, ví dụ 8
```

Chỉ `A` và `B` được huấn luyện. `B` bắt đầu bằng 0 nên lúc đầu mô hình y hệt bản gốc. `α / r` là hệ số tỷ lệ. Học xong có thể cộng `B A` vào `W`, mô hình chạy nhanh như cũ. Phần lưu lại, gọi là **adapter**, chỉ gồm `A` và `B`.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU). Mô hình của bài rất nhỏ nên không cần GPU. Với mô hình thật, roadmap tính là cần thuê GPU; script cho việc đó ở cuối phần này và **chưa được chạy**.

## Ví dụ mẫu (I Do): đổi định dạng câu trả lời

Mô hình gốc trả lời `hỏi giờ` bằng `dạ bảy .`. Ta muốn `đáp bảy !`. Dữ liệu fine-tune chỉ có 5 chủ đề; 3 chủ đề còn lại (`world.py`) để xem mô hình có giữ được nội dung không.

@@code lora.py

Mô hình là `TinyGPT` trong `model.py`. `add_lora` đóng băng cả mô hình rồi bọc từng lớp `Linear`; tham số duy nhất còn `requires_grad` là `a` và `b`.

@@code demo_lora.py

@@out demo_lora.py

Trước khi huấn luyện mô hình trả lời như cũ, sau đó theo định dạng mới. Trọng số đóng băng không đổi một bit, và gộp xong thì không còn lớp LoRA nào mà kết quả vẫn thế.

## Đo cái đã mất

@@func train.py scores

@@code demo_compare.py

@@out demo_compare.py

Cả ba cách đều học được định dạng, kể cả cho chủ đề chưa thấy. Khác nhau ở cột cuối:

- **Fine-tune đầy đủ** làm mất gần hết nội dung của 3 chủ đề không có trong dữ liệu: 0.1.
- **LoRA rank 1** giữ được 0.9, huấn luyện khoảng 2% số trọng số.
- **Rank 4** tự do hơn nên trôi nhiều hơn: 0.6.

Đây là mô hình đồ chơi và trung bình của 3 seed; đừng đọc thành "rank 1 luôn tốt nhất". Với việc khó hơn, rank quá nhỏ sẽ không học nổi. Bài học mang theo là **cách đo**: luôn giữ một bộ eval cho những thứ mô hình đã làm được trước khi fine-tune.

## Trên mô hình thật

`peft_full.py` làm cùng việc với thư viện PEFT trên `Qwen/Qwen3-0.6B`. Nó tải mô hình và cần GPU để chạy trong thời gian hợp lý; bài này chỉ kiểm rằng file đúng cú pháp.

@@code peft_full.py

Với dự án thật: tách dữ liệu train và eval trước, chấm mô hình gốc trước khi huấn luyện, và kiểm giấy phép của mô hình và dữ liệu.

## Cùng làm (We Do): đếm tham số

Một lớp `Linear` từ 4096 sang 4096, rank 8:

```text
W gốc   : 4096 × ____ = 16777216
A       : ____ × 4096 = 32768
B       : 4096 × 8    = ____
tỷ lệ   : (32768 + 32768) / 16777216 ≈ ____ %
```

Gợi ý: `A` nhận đầu vào, `B` cho đầu ra, cả hai chỉ dày `r`.

Đáp án: `4096`, `8`, `32768`, `0.39`.

## Tự làm (You Do)

1. `lora_parameters(in_features, out_features, rank)`.
2. `adapter_megabytes(layers, in_features, out_features, rank, bytes_per_number)`.
3. `next_step(...)`: với một việc đã có bộ eval, trả `"rag"`, `"prompt"`, `"fine-tune"` hoặc `"collect examples"`.

Lời giải (`solutions.py`, được test trong `test_lora.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **`B` không bằng 0.** Mô hình đã khác trước khi học một bước nào.
2. **Gộp mà quên `α / r`.** Kết quả sau gộp khác lúc huấn luyện. Luôn so đầu ra trước và sau khi gộp.
3. **Gắn adapter vào mô hình gốc khác.** Không báo lỗi vì shape khớp, nhưng câu trả lời khác. Ghi rõ tên và phiên bản mô hình gốc cùng adapter.
4. **Quên đóng băng.** Bạn đang fine-tune đầy đủ cộng thêm LoRA.

# Tóm tắt

- Thử prompt và RAG trước; fine-tune khi có eval chứng minh cần.
- LoRA: `W` đóng băng, học `A` và `B` hạng thấp, `B` bắt đầu bằng 0.
- Adapter nhỏ, gộp được vào `W`, chỉ đúng với mô hình gốc của nó.
- Đo cả việc mới lẫn việc cũ: fine-tune có thể làm mô hình quên.

Bài tiếp theo: `042-quantization-serving`, làm mô hình nhỏ lại để phục vụ.
=====QUIZ
# Quiz: LoRA

Trả lời mà không mở lại bài.

1. Công ty đổi chính sách đổi trả mỗi tháng. Fine-tune hay RAG? Vì sao?
2. Viết công thức đầu ra của một lớp LoRA.
3. Vì sao `B` khởi tạo bằng 0?
4. Lớp 1000×1000, rank 4. Số tham số huấn luyện?
5. Adapter gồm những gì, và dùng được với mô hình nào?
6. Sau fine-tune, việc mới đạt 100% nhưng khách báo việc cũ hỏng. Đáng lẽ bạn phải có gì?
7. Kết quả sau khi gộp khác lúc đánh giá. Kiểm cái gì?
8. Khi nào fine-tune đáng thử?

<details><summary>Đáp án gợi ý</summary>

1. RAG: sự kiện đổi thì sửa tài liệu, không huấn luyện lại.
2. `W x + (α/r) · B(A x)`.
3. Để lúc bắt đầu mô hình y như gốc.
4. `4×1000 + 1000×4 = 8000`.
5. Các ma trận `A`, `B` (và cấu hình); chỉ đúng mô hình gốc đã huấn luyện cùng.
6. Một bộ eval cho việc cũ, chấm trước và sau. Sai thường gặp: chỉ chấm việc mới.
7. Hệ số `α/r` và việc gộp đúng mô hình gốc.
8. Prompt và RAG đã thử mà eval chưa đạt, và có đủ ví dụ tốt.

</details>
