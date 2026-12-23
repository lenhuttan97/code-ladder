title: Vòng lặp huấn luyện
+ https://docs.pytorch.org/tutorials/beginner/introyt/trainingyt.html  # thứ tự zero_grad, forward, loss, backward, step; train() và eval(); đánh giá trên tập kiểm tra
+ https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html  # checkpoint gồm model và optimizer; torch.load(weights_only=True)
+ https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html  # đầu vào là logits chưa chuẩn hóa

# Mục tiêu

Sau bài này, người học làm được:

1. Tính cross-entropy bằng tay và đối chiếu với PyTorch.
2. Viết vòng lặp huấn luyện gồm forward, loss, backward và cập nhật trọng số.
3. Đánh giá mô hình trên phần dữ liệu nó không học.
4. Lưu checkpoint đủ để huấn luyện tiếp mà kết quả không đổi.

# Giải thích

Bài 044 dựng được khối transformer, nhưng trọng số của nó là số ngẫu nhiên. **Huấn luyện** là sửa dần các số đó để mô hình đoán token kế tiếp đúng hơn.

## 1. Loss: một con số nói mô hình sai bao nhiêu

Mô hình cho mỗi token có thể đứng tiếp theo một điểm, gọi là **logit**. `softmax` đổi logit thành xác suất. **Cross-entropy** là `-ln` của xác suất mà mô hình đặt cho token đúng. Đoán chắc và đúng thì loss gần 0. Đặt xác suất thấp cho token đúng thì loss lớn.

Mô hình chưa học gì coi mọi ký tự như nhau, nên loss của nó quanh `ln(số ký tự)`. Số này giúp bạn phát hiện lỗi ngay ở bước đầu.

## 2. Một bước cập nhật

```text
zero_grad   xóa gradient cũ
forward     tính dự đoán và loss
backward    tính gradient: loss đổi thế nào khi mỗi trọng số đổi một chút
step        optimizer dời trọng số ngược chiều gradient
```

**Optimizer** quyết định dời bao xa. SGD lấy `w = w - lr × grad`, với `lr` là **learning rate**. AdamW, thường dùng cho transformer, còn nhớ gradient của các bước trước để chỉnh bước đi cho từng trọng số.

## 3. Train và validation

Loss trên dữ liệu đã học chỉ cho biết mô hình nhớ được gì. Vì vậy ta giữ lại một phần dữ liệu, gọi là **validation**, không cho học, và đo loss trên đó. Khi đo, gọi `model.eval()` và tắt gradient bằng `torch.no_grad()`.

## 4. Checkpoint

**Checkpoint** là file ghi trạng thái để dừng rồi chạy tiếp. Trọng số chưa đủ: AdamW có trạng thái riêng, và bộ sinh số ngẫu nhiên đang chọn batch cũng vậy.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, vài chục giây).

## Ví dụ mẫu (I Do): từ một trọng số tới cả mô hình

Bắt đầu với loss của một lần đoán:

@@code demo_loss.py

@@out demo_loss.py

Token đúng được 0.665 xác suất nên loss là `-ln(0.665) = 0.41`. Chú ý `F.cross_entropy` nhận **logit**, không nhận xác suất: nó tự làm `softmax` bên trong.

Tiếp theo, bốn bước cập nhật trên đúng một trọng số, để gradient tính tay được:

@@code demo_step.py

@@out demo_step.py

Ở bước 1, dự đoán là 3 trong khi đáp án 12, gradient `2 × (3 - 12) × 3 = -54`. Gradient âm nghĩa là tăng `w` thì loss giảm, và `w` đi từ 1 lên 3.7.

Bây giờ tới mô hình thật. Dữ liệu là một đoạn văn ngắn tôi viết cho bài này (`data.py`), mỗi **ký tự** là một token. Đích của một cửa sổ là chính nó dịch sang một ký tự:

@@func data.py get_batch

`trainer.py`:

@@func trainer.py loss_on,train,evaluate

`logits` có ba chiều (batch, token, từ vựng), còn `cross_entropy` muốn mỗi hàng một lần đoán, nên ta `flatten` hai chiều đầu. `evaluate` dùng bộ sinh số có seed cố định để mọi lần đo trên cùng các batch; nếu không, đường loss rung theo batch chứ không theo mô hình.

`demo_train.py` huấn luyện một mô hình nhỏ (`TinyGPT` trong `model.py`: hai khối của bài 044):

@@code demo_train.py

@@out demo_train.py

Đọc hai cột cùng nhau. Loss train xuống 0.1: mô hình gần như thuộc lòng 705 ký tự. Loss validation lại **tăng** sau bước 100: càng thuộc lòng, nó càng đoán sai đoạn chưa thấy, và đoán sai một cách tự tin. Đó là **overfitting**. Với dữ liệu nhỏ thế này điều đó là tất yếu; ở đây checkpoint đáng giữ là checkpoint có validation thấp nhất, không phải checkpoint cuối.

## Checkpoint: dừng rồi chạy tiếp

@@func trainer.py save,load

`demo_checkpoint.py` so hai đường: chạy 100 bước liền, và chạy 50 bước, lưu, nạp vào một mô hình mới, chạy 50 bước nữa.

@@code demo_checkpoint.py

@@out demo_checkpoint.py

Đủ ba trạng thái thì hai đường cho trọng số giống nhau từng bit. Thiếu trạng thái optimizer hoặc bộ chọn batch thì khác. Sự trùng khớp này có điều kiện: cùng máy, cùng bản PyTorch, ở đây thêm một luồng CPU. PyTorch không hứa kết quả giống hệt giữa các bản hay các thiết bị khác nhau.

## Cùng làm (We Do): dừng sớm

Giữ lại trọng số có validation thấp nhất và dừng khi nó không cải thiện nữa. Điền chỗ trống:

```python
best, waited = float("inf"), 0
while waited < 3:
    train(model, optimizer, generator, train_data, 50)
    current = evaluate(model, ____)
    if current < best:
        best, waited = current, ____
        save("best.pt", model, optimizer, generator, step=0)
    else:
        waited += ____
```

Gợi ý: đo trên phần mô hình không học, và `waited` đếm số lần **liên tiếp** không cải thiện.

Đáp án: `val_data`, `0`, `1`. Đo trên `train_data` thì loss cứ giảm và vòng lặp không bao giờ dừng đúng lúc.

## Tự làm (You Do)

1. `estimate_loss(model, data)`: đo loss trên các batch cố định và trả mô hình về đúng chế độ (`train` hoặc `eval`) như trước khi gọi.
2. `learning_rate(step, warmup, peak)`: tăng tuyến tính tới `peak` rồi giữ nguyên (**warmup**).
3. `clipped_step(model, optimizer, loss, max_norm)`: cập nhật một bước với độ dài gradient bị giới hạn, dùng `torch.nn.utils.clip_grad_norm_`.

Lời giải (`solutions.py`, được test trong `test_trainer.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Quên `zero_grad`.** `backward` **cộng** vào gradient cũ: 3, 6, 9. Mỗi bước đi theo tổng của mọi bước trước.
2. **`softmax` trước `cross_entropy`.** Mô hình đoán gần như chắc chắn đúng mà loss vẫn là 0.551, vì `softmax` bị áp hai lần. Đưa thẳng logit.
3. **Đánh giá ở chế độ `train`.** `Dropout` vẫn tắt ngẫu nhiên một số giá trị và nhân phần còn lại lên. Gọi `eval()` khi đo, rồi `train()` khi học tiếp. `no_grad` không thay cho `eval()`.
4. **Cộng dồn tensor loss.** `total` giữ cả đồ thị tính của mọi bước, bộ nhớ tăng dần. Dùng `loss.item()` để lấy số thường.

# Tóm tắt

- Loss của mô hình chưa học quanh `ln(kích thước từ vựng)`.
- Mỗi bước: `zero_grad`, forward, loss, `backward`, `step`.
- Đo trên dữ liệu không học, với `eval()` và `no_grad()`.
- Train giảm mà validation tăng là overfitting.
- Checkpoint đủ để chạy tiếp: trọng số, optimizer, trạng thái số ngẫu nhiên, số bước.

Bài tiếp theo: `046-train-small-model`, dữ liệu nhiều hơn và đọc đường loss.
=====QUIZ
# Quiz: vòng lặp huấn luyện

Trả lời mà không mở lại bài.

1. Mô hình chưa huấn luyện, từ vựng 100 ký tự. Loss khoảng bao nhiêu?
2. Kể các việc trong một bước huấn luyện, đúng thứ tự.
3. `w = 2`, gradient 4, learning rate 0.1, dùng SGD. `w` mới?
4. Tìm lỗi: `loss = F.cross_entropy(logits.softmax(-1), target)`.
5. Vòng lặp chạy không báo lỗi nhưng loss nhảy loạn, và bạn không thấy dòng `zero_grad`. Vì sao đó là nguyên nhân?
6. `eval()` và `no_grad()` làm hai việc khác nhau nào?
7. Train loss 0.1, validation loss 4.5. Chuyện gì xảy ra, bạn làm gì?
8. Nạp checkpoint chỉ có trọng số rồi huấn luyện tiếp. Vì sao kết quả khác với chạy liền?

<details><summary>Đáp án gợi ý</summary>

1. `ln(100) ≈ 4.6`.
2. `zero_grad`, forward, tính loss, `backward`, `step`.
3. `2 - 0.1 × 4 = 1.6`. Sai thường gặp: cộng thành 2.4.
4. `cross_entropy` đã tự làm `softmax`; phải đưa logit.
5. Gradient cộng dồn qua các bước, nên bước đi ngày càng lệch.
6. `eval()` đổi cách chạy của lớp như Dropout; `no_grad()` không ghi đồ thị để tính gradient.
7. Overfitting. Thêm dữ liệu, giảm mô hình, dừng sớm ở điểm validation thấp nhất.
8. AdamW mất trạng thái tích lũy, và các batch được chọn khác đi.

</details>
