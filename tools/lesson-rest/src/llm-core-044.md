title: Transformer và attention từ đầu
+ https://github.com/rasbt/LLMs-from-scratch  # kho tham khảo của roadmap, chỉ xem mục lục; code và lời giải thích của bài này viết riêng
+ https://arxiv.org/abs/1706.03762  # công thức attention, lý do chia cho căn của d_k, multi-head
+ https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html  # hàm dùng để đối chiếu; is_causal và chiều của mask (đọc docstring bản 2.16.0, ngày 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Tính tay một lượt attention cho ba token.
2. Viết self-attention có mask nhân quả bằng PyTorch và so nó với hàm có sẵn.
3. Ghép nhiều head và dựng một khối transformer.
4. Giải thích vì sao mỗi token chỉ được nhìn các token đứng trước nó.

# Giải thích

Bài 002 nói LLM đọc các token đang có rồi đoán token kế tiếp. Bài 022 biến chữ thành vector. Câu hỏi còn lại: vector của một token lấy thông tin từ các token khác bằng cách nào? Câu trả lời là **attention**, phần chính của **transformer**.

Bài dùng PyTorch. Bạn chỉ cần biết **tensor** là mảng số nhiều chiều, `@` là phép nhân ma trận, và `shape` là kích thước từng chiều.

## 1. Ba vector của mỗi token

Từ mỗi vector token, mô hình tạo ba vector bằng ba phép nhân ma trận có trọng số học được:

- **query** (`q`): token này đang tìm gì;
- **key** (`k`): token này có gì để người khác tìm;
- **value** (`v`): nội dung nó đưa ra khi được chọn.

Điểm của token A đối với token B là tích vô hướng `q_A · k_B`. Điểm cao nghĩa là A nên lấy nhiều từ B. `softmax` đổi một hàng điểm thành các **trọng số** không âm, cộng lại bằng 1. Đầu ra của A là tổng các `v`, mỗi `v` nhân với trọng số của nó.

Cả bảng viết gọn thành công thức trong bài báo *Attention Is All You Need*:

```text
Attention(Q, K, V) = softmax(Q Kᵀ / √d_k) V        d_k = số chiều của mỗi key
```

Phép chia cho `√d_k` có lý do: nếu các thành phần của `q` và `k` có phương sai 1 và độc lập, tích vô hướng của chúng có phương sai `d_k`. Vector càng dài thì điểm càng lớn, và `softmax` của các số lớn dồn gần hết trọng số vào một chỗ.

## 2. Mask nhân quả

Mô hình ngôn ngữ học đoán token kế tiếp. Nếu token thứ 2 được nhìn token thứ 3, nó đã thấy đáp án. Vì vậy trước `softmax`, ta đặt điểm của mọi token **đứng sau** thành âm vô cực. `softmax` biến âm vô cực thành trọng số 0.

## 3. Nhiều head

Một lượt attention chỉ trộn thông tin theo một kiểu. **Multi-head attention** chia vector thành nhiều phần, chạy attention riêng cho từng phần song song, rồi nối kết quả lại. Mỗi phần gọi là một **head** và có thể học một kiểu quan hệ khác nhau.

## 4. Khối transformer

Một **khối** gồm hai bước:

```text
x = x + attention(layernorm(x))      các token trao đổi thông tin
x = x + feed_forward(layernorm(x))   mỗi token tự xử lý, không nhìn token khác
```

- **LayerNorm** đưa các số của mỗi token về trung bình 0, độ lệch 1 (rồi co giãn bằng hai tham số học được).
- `x + ...` là **residual connection**: khối chỉ cần học phần thay đổi, và gradient có đường đi thẳng khi huấn luyện.

Khối ở đây đặt LayerNorm *trước* mỗi bước. Bài báo gốc đặt nó sau. Một mô hình GPT là nhiều khối như vậy xếp chồng.

# Ví dụ

Chạy tất cả bằng `bash run.sh` trong một môi trường có PyTorch 2.16 (bản CPU là đủ).

## Ví dụ mẫu (I Do): attention cho ba token

`model.py`:

@@func model.py attention

Bốn dòng trong hàm ứng với bốn quyết định:

1. `q @ k.transpose(-2, -1)`: mọi query nhân với mọi key, ra bảng `tokens × tokens`. Hàng là người hỏi, cột là người được hỏi.
2. `/ math.sqrt(q.size(-1))`: giữ điểm ở cỡ vừa phải.
3. `masked_fill(future, -inf)`: `triu(diagonal=1)` đánh dấu nửa trên bên phải, tức các token đến sau. Che **trước** `softmax`.
4. `softmax(dim=-1)`: chuẩn hóa theo từng hàng.

`demo_attention.py` chạy hàm với số chọn sẵn để bạn tính tay theo được:

@@code demo_attention.py

@@out demo_attention.py

Lấy hàng `đen`: điểm `[1, 1, 2]`. Token thứ ba đến sau nên bị che, còn `[1, 1]`. Hai điểm bằng nhau nên trọng số 0.5 và 0.5, đầu ra là trung bình của hai `v` đầu: `[5, 5]`. Với `ngủ`, điểm `[0, 2, 2]` chia `√2` thành `[0, 1.41, 1.41]`, nên từ `mèo` chỉ lấy 0.11.

## Nhiều head và một khối

@@func model.py MultiHeadAttention,Block

Một lớp `Linear` tạo cả `q`, `k`, `v`, rồi `chunk` cắt làm ba. Sau đó `view` và `transpose` đưa chiều head lên trước, để hàm `attention` chạy cho mọi head cùng lúc: nó chỉ quan tâm hai chiều cuối.

@@code demo_block.py

@@out demo_block.py

Hình dạng vào và ra giống nhau, nên có thể xếp bao nhiêu khối cũng được. Thay token thứ 4 thì chỉ token 4 và 5 đổi. Ba token đầu không nhìn thấy nó: đó là mask nhân quả đang làm việc.

## Kiểm tra với PyTorch

`test_attention.py` so hàm tự viết với hàm có sẵn trên tensor ngẫu nhiên:

```python
ours, _ = attention(self.q, self.k, self.v)
theirs = F.scaled_dot_product_attention(self.q, self.k, self.v, is_causal=True)
torch.testing.assert_close(ours, theirs)
```

Test còn kiểm rằng trọng số cho tương lai bằng đúng 0 và mỗi hàng cộng lại bằng 1. Trong dự án thật, hãy gọi `F.scaled_dot_product_attention`: nó có thể dùng kernel nhanh hơn. Bản tự viết là để hiểu.

## Cùng làm (We Do): thêm mask cho token đệm

Các câu trong một batch dài ngắn khác nhau, nên câu ngắn được thêm token đệm (padding). Không token nào nên lấy thông tin từ token đệm. Điền chỗ trống:

```python
def padded_attention(q, k, v, is_pad):          # is_pad: (tokens,), True ở vị trí đệm
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    tokens = scores.size(-1)
    future = torch.ones(tokens, tokens, dtype=torch.bool).triu(diagonal=____)
    hidden = future ____ is_pad[None, :]
    return scores.masked_fill(hidden, ____).softmax(dim=____) @ v
```

Gợi ý: một ô bị che nếu nó ở tương lai **hoặc** cột của nó là token đệm.

Đáp án: `1`, `|`, `float("-inf")`, `-1`. `is_pad[None, :]` phát cùng một mask cho mọi hàng, tức che theo cột. Đệm ở cuối câu nên mỗi hàng vẫn còn ít nhất một ô hợp lệ; đệm ở đầu câu sẽ làm cả hàng thành `-inf` và `softmax` trả `nan`.

## Tự làm (You Do)

1. `window_attention(q, k, v, window)`: mỗi token chỉ thấy chính nó và tối đa `window - 1` token trước.
2. `block_parameters(d_model)`: tính số tham số của một `Block` mà không dựng nó. Đối chiếu với 12704 khi `d_model = 32`.
3. `head_weights(block, x)`: trả trọng số của mọi head, shape `(batch, heads, tokens, tokens)`.

Lời giải (`solutions.py`, được test trong `test_attention.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Che sau `softmax`.** Trọng số tương lai thành 0 nhưng các hàng không còn cộng bằng 1. Hàng đầu chỉ còn 0.24, nên đầu ra của nó bị co lại. Che trước, bằng `-inf`.
2. **`softmax(dim=0)`.** PyTorch không báo gì. Trọng số bị chuẩn hóa theo cột, tổng mỗi hàng lộn xộn. Dùng `dim=-1`.
3. **Bỏ `√d_k`.** Với 512 chiều, độ lệch chuẩn của điểm là khoảng 23 thay vì 1. Trọng số lớn nhất lên tới 1.0: token chỉ nhìn một chỗ, và gradient qua `softmax` gần như tắt.
4. **`view` sau `transpose`.** `transpose` chỉ đổi cách đọc bộ nhớ, nên `view` không ghép lại được. Dùng `reshape` (hoặc `.contiguous().view`).
5. **Thử tính nhân quả bằng cách cộng 1 vào một token.** LayerNorm trừ trung bình của token, nên cộng cùng một số vào mọi chiều biến mất ngay trước attention. Test sẽ báo "token sau không đổi" dù mask sai hay đúng. Hãy thay token bằng một vector khác hẳn.

# Tóm tắt

- Mỗi token có query, key, value; trọng số là `softmax` của `q · k / √d_k`.
- Mask nhân quả che tương lai **trước** `softmax`.
- Nhiều head chạy attention song song trên các phần của vector.
- Khối transformer: attention để trao đổi, feed-forward để xử lý, cả hai có LayerNorm và residual.
- Kiểm code tự viết bằng cách so với hàm của thư viện.

Bài tiếp theo: `045-training-loop`, làm cho các trọng số này học được điều gì đó.
=====QUIZ
# Quiz: attention và khối transformer

Trả lời mà không mở lại bài.

1. Query, key, value của một token dùng để làm gì?
2. Viết công thức attention.
3. Vì sao chia cho `√d_k`? Chuyện gì xảy ra khi bỏ nó với vector dài?
4. Ba token có điểm của token thứ hai là `[3, 3, 9]` (giả sử `d_k = 1`), mask nhân quả bật. Trọng số của nó là gì?
5. Tìm lỗi: `w = scores.softmax(-1).masked_fill(future, 0)`.
6. `x` có shape `(2, 10, 64)`, dùng 8 head. Shape của `q` trong hàm attention?
7. Trong một khối, bước nào cho các token trao đổi thông tin, bước nào không?
8. Bạn đổi token cuối của câu. Đầu ra của token nào đổi?

<details><summary>Đáp án gợi ý</summary>

1. Query: đang tìm gì. Key: để token khác chấm điểm. Value: nội dung được lấy đi.
2. `softmax(Q Kᵀ / √d_k) V`.
3. Phương sai của tích vô hướng tăng theo `d_k`; không chia thì `softmax` dồn gần hết vào một token và gradient rất nhỏ.
4. `[0.5, 0.5, 0]`. Sai thường gặp: cho token thứ ba trọng số cao nhất vì điểm 9, quên rằng nó ở tương lai.
5. Che sau `softmax` làm hàng không cộng bằng 1. Phải `masked_fill(future, -inf)` rồi mới `softmax`.
6. `(2, 8, 10, 8)`.
7. Attention trao đổi giữa các token; feed-forward xử lý từng token riêng.
8. Chỉ token cuối, vì không token nào đứng sau để nhìn thấy nó.

</details>
