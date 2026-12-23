title: Huấn luyện mô hình ngôn ngữ nhỏ và đọc đường loss
+ https://github.com/rasbt/LLMs-from-scratch  # kho tham khảo của roadmap, chỉ xem mục lục; code và dữ liệu của bài này viết riêng
+ https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html  # optimizer dùng trong bài
+ https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html  # đầu vào là logits

# Mục tiêu

Sau bài này, người học làm được:

1. Huấn luyện một mô hình ngôn ngữ nhỏ trên CPU và cho nó viết câu.
2. Đọc đường loss: học được, học chưa đủ, thuộc lòng, hay phân kỳ.
3. Tính mức loss thấp nhất có thể để biết khi nào nên dừng.
4. Đánh giá mô hình bằng câu nó viết ra, không chỉ bằng loss.

# Giải thích

Bài 045 có vòng lặp huấn luyện. Bài này dùng nó cho tới cùng: huấn luyện, nhìn đường loss, rồi kiểm tra mô hình viết gì.

## 1. Một ngôn ngữ đủ nhỏ để chấm được

Văn bản thật không cho biết một câu mới là "đúng" hay "sai" nếu không có người đọc. Vì vậy bài này tự đặt ra một ngôn ngữ: mọi câu có dạng *thời gian, ai, làm gì, với gì, ở đâu*, và ai chỉ làm được việc của mình (bà nấu cơm, mèo bắt chuột). Máy liệt kê được mọi câu đúng, nên chấm được từng câu mô hình viết.

Ta giữ lại 20% số câu không cho học. Nếu mô hình viết ra được những câu đó, nó đã học **quy tắc**, không chỉ chép lại.

Mỗi **từ** ở đây là một token. Mô hình thật tách từ thành mảnh nhỏ hơn (bài 002), nhưng cách huấn luyện giống nhau.

## 2. Loss có đáy

Mỗi câu đúng được chọn ngẫu nhiên đều nhau, nên ngay cả mô hình hoàn hảo cũng không biết trước câu nào sẽ tới. Đoán cả câu tốn `ln(số câu)`, chia cho 7 token thì ra loss thấp nhất cho mỗi token. Loss không về 0 được, và biết đáy giúp bạn khỏi huấn luyện vô ích.

## 3. Temperature khi viết

Mô hình viết từng token bằng vòng lặp của bài 002: lấy logit của vị trí cuối, chia cho **temperature**, `softmax`, rồi bốc một token theo xác suất. Temperature thấp làm token mạnh nhất lấn át; cao làm xác suất phẳng ra.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một phút).

## Ví dụ mẫu (I Do): từ dữ liệu tới câu mới

Mô hình là `TinyGPT` của bài 045 (`model.py`). `corpus.py` định nghĩa ngôn ngữ:

@@func corpus.py all_sentences,split,stream

`split` xáo với seed cố định rồi cắt 80/20 trên **câu**, không trên token, để không câu nào nằm ở cả hai bên.

@@code demo_corpus.py

@@out demo_corpus.py

Hai mốc để đọc đường loss: đoán mò là 3.91, hoàn hảo là 1.00.

Vòng huấn luyện giống bài 045. Phần mới là viết câu:

@@func trainer.py sample,score

Mỗi câu bắt đầu sau dấu `.`, mô hình thêm đúng 7 token. `score` trả hai tỷ lệ: câu đúng, và câu đúng **chưa từng thấy**.

@@code demo_train.py

@@out demo_train.py

Đọc đường loss:

- Bước 0 là 4.1, quanh mốc đoán mò. Nếu khác xa, hãy nghi code.
- Phần lớn việc học nằm trong vài chục bước đầu.
- Từ khoảng bước 75, loss nằm ở 1.0, đúng đáy. Huấn luyện thêm không thêm được gì.
- Train và validation đi cùng nhau: mô hình không thuộc lòng riêng tập train.

Đọc câu viết ra:

- Temperature 0.2 viết đúng nhưng lặp: dưới 300 câu khác nhau trong 500 lần.
- Temperature 1.0 đúng trên 90% và viết được câu chưa từng thấy.
- Temperature 3.0 nhiều câu khác nhau, phần lớn sai.

## Khi đường loss xấu: thuộc lòng

Cho mô hình đúng 40 câu:

@@code demo_overfit.py

@@out demo_overfit.py

Train xuống 0.6, **thấp hơn đáy** 1.00 của cả ngôn ngữ. Đó là dấu hiệu rõ: mô hình chỉ còn phải chọn giữa 40 câu (`ln(40)/7` khoảng 0.5). Validation tăng dần. Câu viết ra vẫn đúng, vì nó chép câu đã học, nhưng hầu như không có câu mới. Chỉ nhìn tỷ lệ đúng thì bạn tưởng mô hình tốt.

## Khi learning rate sai

@@code demo_rates.py

@@out demo_rates.py

Quá nhỏ: loss giảm nhưng chậm tới mức 300 bước chưa được một nửa. Quá lớn: mỗi bước nhảy quá đà và loss tăng vọt.

## Cùng làm (We Do): chọn token mạnh nhất

Viết kiểu **greedy**: luôn lấy token có logit cao nhất. Điền chỗ trống:

```python
ids = torch.full((1, 1), TO_ID["."])
for _ in range(7):
    logits = model(ids)[:, ____]
    next_id = logits.____(dim=-1, keepdim=True)
    ids = torch.cat([ids, next_id], dim=____)
```

Gợi ý: chỉ vị trí cuối đoán token tiếp theo, và chuỗi dài thêm theo chiều token.

Đáp án: `-1`, `argmax`, `1`. Greedy bắt đầu từ cùng một chỗ thì lần nào cũng ra cùng một câu.

## Tự làm (You Do)

1. `perplexity(loss)`: đổi loss thành "số lựa chọn ngang nhau", bằng `exp(loss)`. Loss 1.0 ứng với mấy lựa chọn?
2. `top_k(logits, k)`: giữ `k` logit cao nhất, còn lại thành `-inf`, để lấy mẫu chỉ trong số đó.
3. `diagnose(history)`: từ danh sách `(step, train, validation)` trả `"ok"`, `"underfit"`, `"overfit"` hoặc `"diverged"`.

Lời giải (`solutions.py`, được test trong `test_lm.py` trên các lần chạy thật):

@@code solutions.py

Ngưỡng trong `diagnose` chỉ hợp với bài này. Với dữ liệu khác, hãy đặt lại theo mốc đoán mò và đáy của nó.

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Chê loss 1.0 là cao.** Con số chỉ có nghĩa khi so với mốc. Ở đây 1.0 là tốt nhất có thể.
2. **Chấm mô hình chỉ bằng tỷ lệ đúng.** In một câu 500 lần cũng đúng 100%. Đo thêm độ đa dạng và câu chưa thấy.
3. **Đưa vào nhiều token hơn `BLOCK`.** Bảng vị trí chỉ có 21 hàng nên token thứ 22 không có vector vị trí: `IndexError`. Cắt giữ các token cuối.
4. **Chia dữ liệu sau khi đã trộn thành chuỗi token.** Cùng một câu sẽ nằm ở cả train và validation, và validation không còn đo được gì. Chia theo câu (hoặc theo tài liệu) trước.

# Tóm tắt

- Tính mốc đoán mò và đáy trước khi nhìn đường loss.
- Train và validation cùng xuống rồi nằm ngang: đã học xong.
- Train xuống dưới đáy, validation lên: thuộc lòng.
- Loss không giảm: learning rate quá nhỏ; loss tăng vọt: quá lớn.
- Kiểm câu viết ra theo cả đúng, mới và đa dạng.

Bài tiếp theo: `047-rlhf-and-dpo`, chỉnh một mô hình đã học theo câu trả lời được ưa thích hơn.
=====QUIZ
# Quiz: huấn luyện mô hình nhỏ

Trả lời mà không mở lại bài.

1. Từ vựng 50 từ. Loss của mô hình chưa huấn luyện quanh bao nhiêu?
2. Vì sao mô hình hoàn hảo vẫn có loss lớn hơn 0 ở bài này?
3. Train 0.6, validation 2.6, đáy của ngôn ngữ 1.0. Bạn kết luận gì từ riêng con số train?
4. Loss đi từ 4.1 lên hơn 100. Nguyên nhân thường gặp nhất trong bài là gì?
5. Temperature 0.2 và 3.0 khác nhau thế nào ở câu viết ra?
6. Một mô hình viết 100% câu đúng. Bạn cần hỏi thêm gì?
7. Mô hình có 21 vị trí, bạn đưa 30 token. Chuyện gì xảy ra và sửa thế nào?
8. Vì sao phải chia train và validation theo câu?

<details><summary>Đáp án gợi ý</summary>

1. `ln(50) ≈ 3.9`.
2. Câu tiếp theo được chọn ngẫu nhiên, không ai đoán trước được.
3. Thấp hơn đáy nghĩa là nó thuộc lòng một tập nhỏ hơn cả ngôn ngữ. Sai thường gặp: coi train thấp là tốt.
4. Learning rate quá lớn.
5. 0.2 đúng nhưng lặp; 3.0 đa dạng nhưng sai nhiều.
6. Có bao nhiêu câu khác nhau, và bao nhiêu câu không có trong dữ liệu train.
7. `IndexError`; chỉ giữ 21 token cuối.
8. Để không câu nào xuất hiện ở cả hai bên.

</details>
