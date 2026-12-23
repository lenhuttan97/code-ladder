title: "RLHF và DPO: học từ sở thích"
+ https://arxiv.org/abs/2305.18290  # DPO: mục tiêu RLHF có ràng buộc KL, công thức loss, trọng số theo từng cặp
+ https://arxiv.org/abs/2203.02155  # InstructGPT: học có giám sát, rồi xếp hạng và RLHF (đọc tóm tắt)
+ https://rlhfbook.com/  # chỉ mở trang chủ để đối chiếu tên gọi; không diễn giải (CC BY-NC-SA)

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao và bằng cách nào mô hình học từ các cặp "câu này hơn câu kia".
2. Viết loss DPO và nói từng số hạng dùng để làm gì.
3. So sánh RLHF với DPO về dữ liệu, mô hình phụ và cách huấn luyện.
4. Phát hiện hai cách hỏng: người chấm dễ dãi, và mô hình trôi xa khỏi chỗ xuất phát.

# Giải thích

Bài 046 dạy mô hình đoán token kế tiếp. Bài 041 (LoRA) chỉnh mô hình theo câu trả lời mẫu. Nhưng nhiều khi viết ra câu mẫu hoàn hảo thì khó, còn chọn câu tốt hơn trong hai câu thì dễ. Dữ liệu dạng đó gọi là **preference**: `(câu hỏi, câu được chọn, câu bị loại)`.

Bài báo InstructGPT mô tả cách làm phổ biến: trước tiên huấn luyện có giám sát trên câu trả lời mẫu, sau đó thu các bảng xếp hạng của người chấm và học tiếp từ chúng.

## 1. RLHF: hai giai đoạn

**RLHF** (reinforcement learning from human feedback):

1. Huấn luyện một **reward model** cho điểm câu trả lời, sao cho câu được chọn điểm cao hơn. Xác suất người chấm thích `a` hơn `b` được mô hình hóa là `σ(r(a) - r(b))`, với `σ` là hàm sigmoid (mô hình Bradley-Terry).
2. Cho mô hình sinh câu trả lời, chấm bằng reward model, rồi tăng xác suất của câu điểm cao bằng học tăng cường.

Đi kèm là một **khoản phạt KL**: KL đo phân phối của mô hình đã khác **mô hình gốc** (reference) bao xa. Không có nó, mô hình sẽ lao vào bất cứ câu nào làm reward model thích, kể cả câu vô nghĩa.

## 2. DPO: một giai đoạn

**DPO** (Direct Preference Optimization) giải cùng bài toán đó mà không cần reward model riêng và không cần sinh câu khi huấn luyện. Ý chính: phần thưởng có thể viết bằng chính mô hình:

```text
r(x, y) = β · [ log π(y|x) - log π_ref(y|x) ]
```

`π` là mô hình đang học, `π_ref` là bản gốc được **đóng băng**. Thay vào `σ(r(chọn) - r(loại))` ta được loss:

```text
L = -log σ( r(x, y_chọn) - r(x, y_loại) )
```

Lúc bắt đầu `π = π_ref`, mọi `r` bằng 0 và loss bằng `-log σ(0) = ln 2`. Gradient đẩy xác suất câu được chọn lên, câu bị loại xuống. Mức đẩy của mỗi cặp là `σ(r_loại - r_chọn)`: cặp đang xếp sai bị đẩy mạnh, cặp đã đúng xa thì gần như thôi.

`β` là hệ số chung của phần thưởng. Trong bài toán gốc nó điều chỉnh mức phạt khi rời xa mô hình gốc.

| | RLHF | DPO |
|---|---|---|
| Mô hình phụ | reward model | không |
| Khi huấn luyện | phải sinh câu trả lời | chỉ cần cặp có sẵn |
| Giữ gần mô hình gốc | khoản phạt KL | nằm trong công thức của `r` |
| Độ phức tạp | cao, dễ mất ổn định | một loss phân loại |

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, dưới một phút).

## Ví dụ mẫu (I Do): dạy mô hình nói lễ phép

Thế giới của bài rất nhỏ (`world.py`): 8 chủ đề, mỗi câu hỏi là `hỏi <chủ đề>`, mỗi câu trả lời là `<dạ hoặc hả> <nội dung> .`. Chỉ có 16 câu trả lời khả dĩ, nên ta tính được **chính xác** xác suất mô hình nói lễ phép, nói đúng, và KL.

Mô hình gốc (`pretrain` trong `policy.py`, dùng `TinyGPT` trong `model.py` của bài 046) trả lời đúng, nhưng `dạ` và `hả` ngang nhau. Trước hết là xác suất của cả câu trả lời:

@@func policy.py response_log_prob

`π(y|x)` là tích xác suất của từng token trong câu trả lời, nên log của nó là tổng. Token của câu hỏi không tính.

Rồi loss:

@@func dpo.py dpo_loss,train_dpo

Hai chi tiết quyết định: phần của `reference` tính trong `no_grad`, và `train_dpo` học trên một **bản sao**.

Dữ liệu preference viết bằng quy tắc, thay cho người chấm: cùng nội dung, câu `dạ` thắng. Hai chủ đề cuối không bao giờ xuất hiện trong dữ liệu này.

@@code demo_dpo.py

@@out demo_dpo.py

Mô hình học **kiểu**, không chỉ học sáu câu: ở hai chủ đề chưa thấy nó cũng nói `dạ`. Nhưng để ý `P(correct)` ở đó giảm xuống 0.9. Loss chỉ nói về sáu cặp; mọi thứ ngoài các cặp đó có thể xê dịch mà không ai bị phạt.

## RLHF cho cùng việc

@@func rlhf.py RewardModel,train_reward,train_policy

Reward model ở đây cực đơn giản: mỗi từ một điểm. `train_policy` là REINFORCE: bốc câu trả lời, tính `reward - β × (log π - log π_ref)`, rồi tăng xác suất câu cao hơn trung bình.

@@code demo_rlhf.py

@@out demo_rlhf.py

Cùng đích đến, nhiều mảnh hơn: một mô hình nữa phải huấn luyện, và vòng lặp phải sinh câu.

## Người chấm dễ dãi

Giờ người chấm thích câu lễ phép kể cả khi nó **sai**:

@@func preferences.py flattery

@@code demo_flattery.py

@@out demo_flattery.py

Loss DPO không biết đúng sai. Nó tối ưu đúng cái được chọn, và mô hình từ đúng gần 100% thành sai hết trên các chủ đề đó. Mô hình thật cũng chịu rủi ro này: nếu người chấm ưa câu dài, tự tin hay nịnh, mô hình học đúng như vậy.

## Trôi xa, và cách kéo lại

@@code demo_drift.py

@@out demo_drift.py

Huấn luyện lâu hơn thì KL tăng và câu đúng mất dần, dù `P(polite)` đã bằng 1.0 từ sớm. Thêm cặp **chất lượng** (cùng lễ phép, câu đúng thắng) giữ được nội dung. Bài học: dữ liệu preference phải nói cả về thứ bạn muốn **giữ**, và phải đo cả thứ đó sau khi huấn luyện.

## Cùng làm (We Do): tính một cặp bằng tay

Mô hình đang đặt `log π = -2.0` cho câu được chọn và `-1.0` cho câu bị loại. Mô hình gốc đặt `-1.5` cho cả hai. Với `β = 1`:

```text
r_chọn = 1 × (-2.0 - (____)) = ____
r_loại = 1 × (-1.0 - (-1.5)) = ____
loss   = -log σ(r_chọn - r_loại) = -log σ(____) ≈ 1.31
```

Gợi ý: phần thưởng luôn so với mô hình gốc, không so hai câu trực tiếp.

Đáp án: `-1.5`, `-0.5`, `0.5`, `-1`. Loss lớn hơn `ln 2 ≈ 0.69` vì cặp này đang bị xếp sai.

## Tự làm (You Do)

1. `preference_accuracy(model, reference, preferences)`: tỷ lệ cặp mà `r` của câu được chọn cao hơn.
2. `pair_weight(r_chosen, r_rejected)`: mức đẩy của một cặp. Kiểm tra bằng autograd.
3. `quality_pairs(topics, answers)`: câu đúng thắng **mọi** câu sai cùng kiểu lễ phép. Huấn luyện với nó và so với `demo_drift.py`.

Lời giải (`solutions.py`, được test trong `test_dpo.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Không đóng băng mô hình gốc.** Dùng chính mô hình làm reference thì `r` luôn bằng 0: loss nằm ở 0.693 mãi, trong khi gradient vẫn đẩy trọng số. Sao chép mô hình trước khi học.
2. **Đảo `chosen` và `rejected`.** Không lỗi, loss vẫn giảm, mô hình học đúng điều ngược lại. In vài cặp ra đọc trước khi huấn luyện.
3. **Chỉ nhìn loss.** Ở ví dụ người chấm dễ dãi, loss giảm đẹp trong khi câu trả lời sai hết. Đo trên tiêu chí bạn thật sự cần, gồm cả những thứ không nằm trong preference.
4. **Coi DPO là tự giữ mô hình gần gốc.** Công thức tính phần thưởng so với gốc, nhưng huấn luyện đủ lâu vẫn đi xa. Theo dõi KL hoặc chất lượng trên tập riêng và dừng kịp.

# Tóm tắt

- Preference data là cặp câu được chọn và bị loại.
- RLHF: reward model, rồi học tăng cường có phạt KL.
- DPO: `r = β(log π - log π_ref)` và một loss sigmoid trên từng cặp.
- Mô hình học đúng thứ người chấm thưởng, kể cả khi thứ đó sai.
- Luôn đo cả cái bạn muốn thay đổi và cái bạn muốn giữ.

Bài tiếp theo: `048-reasoning-models`, dùng học tăng cường để tạo khả năng suy luận.
=====QUIZ
# Quiz: RLHF và DPO

Trả lời mà không mở lại bài.

1. Một mẫu preference gồm những gì?
2. Kể hai giai đoạn của RLHF.
3. DPO bỏ được những gì so với RLHF?
4. Viết phần thưởng ngầm của DPO và loss của một cặp.
5. Vì sao loss bắt đầu ở 0.693?
6. Loss DPO giữ nguyên ở 0.693 suốt 100 bước. Bạn nghi lỗi gì?
7. Người chấm thường chọn câu dài hơn. Mô hình sau DPO sẽ thế nào? Bạn sửa ở đâu?
8. Sau DPO, tỷ lệ lễ phép đạt 100% nhưng tỷ lệ đúng giảm. Nêu một cách khắc phục.

<details><summary>Đáp án gợi ý</summary>

1. Câu hỏi, câu được chọn, câu bị loại.
2. Huấn luyện reward model từ các so sánh; tối ưu mô hình theo reward đó, có phạt KL.
3. Reward model riêng và việc sinh câu trong lúc huấn luyện.
4. `r = β(log π(y|x) - log π_ref(y|x))`; `-log σ(r_chọn - r_loại)`.
5. Mô hình bằng bản gốc nên hai `r` bằng 0; `-log 0.5 = ln 2`.
6. Reference không phải bản sao đóng băng mà là chính mô hình.
7. Trả lời dài hơn dù không tốt hơn. Sửa dữ liệu và hướng dẫn chấm, thêm cặp mà câu ngắn đúng thắng, đo riêng độ đúng. Sai thường gặp: chỉ chỉnh `β`.
8. Thêm cặp chất lượng, hoặc dừng sớm hơn.

</details>
