---
title: "LLM hoạt động thế nào"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/001-what-is-generative-ai
status: recorded
scene3d: null
sources:
  - https://developers.google.com/machine-learning/crash-course/llm  # token, bảng xác suất, khoảng 4 ký tự tiếng Anh mỗi token, mô hình N-gram
  - https://developers.google.com/machine-learning/crash-course/llm/tuning  # mô hình nền, fine-tuning; prompt không đổi tham số của mô hình
  - https://huggingface.co/docs/transformers/tokenizer_summary  # tách từ thành mảnh nhỏ (subword)
  - https://huggingface.co/docs/transformers/generation_strategies  # greedy search và sampling
  - https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/content-generation-parameters  # temperature; Gemini 3.6 Flash trở đi bỏ qua giá trị người dùng đặt (xem ngày 2026-12-22)
  - https://platform.claude.com/docs/en/api/migration-2026-10-21  # Claude API bỏ temperature, top_p, top_k; gửi lên thì nhận lỗi 400 (xem ngày 2026-12-23)
  - https://github.com/microsoft/generative-ai-for-beginners  # giấy phép MIT; vòng lặp đoán token, temperature
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích token là gì và vì sao số token khác số từ.
- Mô tả vòng lặp đoán token kế tiếp bằng lời của mình.
- Nói temperature thấp và cao làm câu trả lời khác nhau thế nào.
- Phân biệt ba giai đoạn: huấn luyện trước (pretraining), tinh chỉnh (fine-tuning), triển khai (deployment).

# Giải thích

Bài 001 đã nói AI tạo sinh tính xác suất rồi chọn, và LLM là loại làm việc với chữ. Bài này mở nắp LLM ra xem: nó đọc chữ thế nào, viết từng chữ ra sao, và học được những thứ đó từ đâu. Hiểu được vòng lặp này thì bài 003 (vì sao AI bịa) sẽ rất dễ.

## 1. Token: mẩu chữ mà LLM đọc

LLM không đọc theo từ như người. Trước khi tính toán, **bộ tách token** (tokenizer) cắt văn bản thành các mẩu gọi là **token**. Một token có thể là cả từ, một mảnh của từ, hoặc một ký tự như dấu câu. Từ hay gặp thường được giữ nguyên, từ hiếm bị cắt thành nhiều mảnh.

Ví dụ với tiếng Anh, từ `unwatched` có thể thành ba token: `un`, `watch`, `ed`. Nhờ cắt mảnh, mô hình xử lý được cả từ nó chưa từng gặp.

Với tiếng Anh, một token dài khoảng 4 ký tự, và 400 token tương đương khoảng 300 từ. Ngôn ngữ khác thì tỷ lệ khác, nên đừng lấy số từ tiếng Việt làm số token.

## 2. Vòng lặp đoán token kế tiếp

LLM viết câu bằng cách lặp lại một việc nhỏ:

1. Đọc toàn bộ các token đang có.
2. Tính xác suất cho mọi token có thể đứng tiếp theo.
3. Chọn một token.
4. Gắn token đó vào cuối đoạn, rồi quay lại bước 1.

Vòng lặp dừng khi mô hình chọn một token đặc biệt báo "hết", hoặc khi chạm giới hạn độ dài.

Giả sử đoạn đang có là "Hôm nay trời rất ___". Bước 2 cho ra một bảng như sau (số minh họa, và dùng cả từ làm token cho dễ đọc):

| Token tiếp theo | Xác suất |
|---|---:|
| đẹp | 45% |
| nóng | 25% |
| lạnh | 20% |
| mưa | 8% |
| bàn | 2% |

Nếu bước 3 chọn "nóng", đoạn mới là "Hôm nay trời rất nóng" và bảng xác suất cho token sau sẽ khác hẳn. Mỗi token được chọn trở thành đầu vào cho lần đoán sau. Mô hình không soạn sẵn cả câu rồi mới viết ra.

## 3. Temperature: chọn chắc hay chọn thoáng

Ở bước 3, luôn lấy token cao nhất thì câu ổn định, nhưng đoạn dài dễ lặp lại chính nó. Bốc theo xác suất thì câu đa dạng hơn, đổi lại mỗi lần hỏi có thể ra một câu khác.

**Temperature** là nút chỉnh giữa hai kiểu đó:

| Temperature | Token ít khả năng | Câu trả lời |
|---|---|---|
| Thấp | Gần như không được chọn | Ổn định, dễ đoán |
| Cao | Có thêm cơ hội | Đa dạng, dễ bất ngờ, cũng dễ lạc đề |

Với bảng ở mục 2, temperature thấp gần như luôn ra "đẹp". Temperature cao thì "lạnh" hay "mưa" xuất hiện nhiều hơn.

Trong ứng dụng chat, bạn thường không thấy nút này vì nhà cung cấp đã đặt sẵn. Một số mô hình mới còn không cho chỉnh: tài liệu Google Cloud ghi rằng từ Gemini 3.6 Flash trở đi, giá trị temperature người dùng đặt sẽ bị bỏ qua. Claude API từ phiên bản 2026-10-21 thì bỏ hẳn nút này: gửi temperature lên là bị báo lỗi. Ở bậc này bạn chỉ cần nhớ ý tưởng: cùng một câu hỏi ra hai câu trả lời là chuyện bình thường.

## 4. Ba giai đoạn: học rộng, học nghề, đi làm

**Huấn luyện trước (pretraining).** Mô hình đọc lượng văn bản khổng lồ và tập đoán token kế tiếp. Mỗi lần đoán lệch, các con số bên trong nó (gọi là **tham số**) được chỉnh một chút. Kết quả là một **mô hình nền**: nắm ngữ pháp, từ vựng và nhiều kiến thức chung, nhưng chưa được dạy riêng cho việc nào.

**Tinh chỉnh (fine-tuning).** Mô hình nền được huấn luyện thêm trên tập ví dụ nhỏ hơn nhiều, sát với việc cần làm, chẳng hạn các cặp câu hỏi và câu trả lời mẫu. Tham số lại được chỉnh, nên mô hình làm việc đó tốt hơn.

**Triển khai (deployment).** Mô hình được đưa cho người dùng. Bạn gửi yêu cầu, nó chạy vòng lặp ở mục 2 để trả lời. Lúc này tham số **không đổi nữa**. Điều bạn gõ vào chỉ nằm trong cuộc trò chuyện để mô hình đọc.

Giống như một người học phổ thông, rồi học nghề, rồi đi làm. Chỗ khác: khi "đi làm", LLM không tự giỏi lên nhờ những gì khách nói với nó.

## 5. Bản thu nhỏ: đoán từ kế tiếp bằng cách đếm (tùy chọn)

Phần này và các ví dụ Python bên dưới dành cho bạn đã biết chút lập trình. Chưa biết thì đọc kết quả và phần giải thích là đủ, hoặc sang thẳng "Lỗi hay gặp" mục 2.

Một LLM thật có hàng tỷ tham số và được huấn luyện trên lượng văn bản khổng lồ. Tuy vậy, ý tưởng "đoán đơn vị kế tiếp theo mẫu đã thấy" có thể làm thu nhỏ bằng vài dòng Python. Chương trình trong `code/` đọc năm câu, đếm xem sau mỗi từ hay xuất hiện từ nào, rồi chọn từ xuất hiện nhiều nhất.

Bản thu nhỏ này **không phải** LLM. Nó chỉ nhìn một từ phía trước, không có tham số học được, không hiểu ngữ cảnh dài, và không có phân bố xác suất cho cả từ vựng. Nhưng nó cho thấy hai điểm đúng với LLM thật: câu trả lời phản ánh dữ liệu đã thấy, và với thứ chưa gặp thì nó không có cơ sở để đoán.

# Ví dụ

Các file nằm trong `code/`. Chạy `bash code/run.sh` để kiểm tra tất cả. Cần Python 3, chỉ dùng thư viện chuẩn.

## Ví dụ mẫu (I Do): `next_word.py`

```python
from collections import Counter, defaultdict

text = """tôi thích học lập trình
tôi thích ăn phở
tôi thích học tiếng anh
tôi muốn ăn phở
hôm nay tôi học lập trình"""

after = defaultdict(Counter)
for line in text.split("\n"):
    words = line.split()
    for current, following in zip(words, words[1:]):
        after[current][following] += 1


def predict(word):
    if word not in after:
        return None
    return after[word].most_common(1)[0][0]


print(dict(after["tôi"]))
print(predict("tôi"))
print(predict("thích"))
print(predict("học"))
print(predict("xin"))
```

Kết quả:

```text
{'thích': 3, 'muốn': 1, 'học': 1}
thích
học
lập
None
```

Cách chương trình đi tới kết quả:

- `after["tôi"]` đếm từ đứng sau "tôi" trong năm câu: "thích" ba lần, "muốn" một lần, "học" một lần.
- `predict("tôi")` chọn "thích" vì đó là từ đứng sau nhiều nhất. Đây là cách chọn giống greedy: lấy lựa chọn có số đếm cao nhất.
- `predict("học")` trả về "lập": sau "học" có "lập" hai lần và "tiếng" một lần.
- `predict("xin")` trả về `None` vì "xin" chưa xuất hiện trong dữ liệu.

So với LLM thật: LLM không cần thấy nguyên từ "xin" mới xử lý được. Tokenizer của nó có thể tách "xin" thành mảnh nhỏ hơn và vẫn tính xác suất cho token tiếp theo. Vì lúc nào cũng có lựa chọn, LLM thật hiếm khi trả `None`; nó có thể viết tiếp một câu nghe hợp lý dù chưa có thông tin đúng.

## Cùng làm (We Do): sinh cả câu

Ý tưởng: lặp lại việc đoán, mỗi lần dùng từ vừa đoán làm đầu vào. Hoàn thành hàm `generate`:

```python
def generate(start, length):
    result = [start]
    for _ in range(length):
        next_word = ____
        if next_word is None:
            break
        ____
    return " ".join(result)


print(generate("tôi", 4))
```

Gợi ý: đoán tiếp thì phải dựa vào từ nào trong `result`? Đoán xong mà không cất từ đó lại thì lần lặp sau có gì để dựa vào?

Đáp án (file `we_do_next_word.py`, đã chạy và kiểm tra):

```python
next_word = predict(result[-1])
result.append(next_word)
```

Kết quả:

```text
tôi thích học lập trình
```

Chương trình đã "viết" ra một câu, từng từ một, giống LLM làm ở quy mô lớn hơn nhiều. Điểm khác: nó chỉ chọn theo số đếm trong năm câu và chỉ nhìn một từ trước đó.

## Tự làm (You Do)

1. `you_do_1.py`: in hai từ hay đứng sau "học" nhất, kèm số lần. Kết quả mong đợi: `[('lập', 2), ('tiếng', 1)]`.
2. `you_do_2.py`: với mỗi từ trong danh sách `["ăn", "trình", "xin"]`, in `từ -> từ đoán được`, hoặc `từ -> không biết` nếu chưa thấy hoặc không có từ nào đứng sau.
3. `you_do_3.py`: với từ "tôi", in từng từ đứng sau cùng số lần và tỷ lệ (làm tròn hai chữ số). Đây là "xác suất" mà mô hình thật cũng tính, chỉ khác là trên hàng tỷ ví dụ.

Lời giải nằm trong `code/`; `run.sh` kiểm tra kết quả.

# Lỗi hay gặp

## 1. Hỏi về thứ mô hình chưa từng thấy

Sai (`broken_unseen.py`):

```python
from collections import Counter

counts = {"tôi": Counter({"thích": 3})}
print(counts["xin"].most_common(1))
```

Lỗi thật:

```text
KeyError: 'xin'
```

Vì sao: từ "xin" không có trong dữ liệu đã đếm, nên truy cập khóa này vào từ điển báo lỗi. Cách sửa: kiểm tra `if word not in after` trước, như hàm `predict`. Ý rộng hơn: LLM thật không báo lỗi như vậy. Nó vẫn chọn một token nghe hợp lý, nên rất dễ nói sai mà vẫn trơn tru (bài 003).

## 2. "Mô hình tra câu trả lời trong kho"

Vì sao sai: LLM không lấy ra câu có sẵn. Nó viết câu mới, từng token một. Vì vậy cùng một câu hỏi có thể ra hai câu trả lời khác nhau, và cũng vì vậy nó viết được câu chưa ai viết.

Nghĩ đúng: coi câu trả lời là bản vừa được soạn, không phải bản trích từ một nguồn.

## 3. "Tôi sửa lỗi cho nó rồi, mai nó sẽ giỏi hơn"

Vì sao sai: tham số không đổi trong lúc trò chuyện. Lời sửa của bạn nằm trong cuộc trò chuyện đó thôi. Một số ứng dụng có chức năng ghi nhớ, nhưng đó là ghi chú được đưa lại vào đầu vào, không phải mô hình học thêm.

Nghĩ đúng: mở cuộc trò chuyện mới thì cung cấp lại thông tin quan trọng.

## 4. "Một token là một từ"

Vì sao sai: `unwatched` là một từ nhưng có thể thành ba token. Tỷ lệ còn đổi theo ngôn ngữ và theo mô hình.

Nghĩ đúng: số từ chỉ giúp ước lượng. Muốn biết chính xác thì dùng công cụ đếm token của mô hình đó.

## 5. "Temperature thấp thì câu trả lời đúng hơn"

Vì sao sai: temperature thấp làm câu trả lời *ổn định* hơn. Nếu token có xác suất cao nhất là sai, mô hình sẽ sai một cách ổn định.

Nghĩ đúng: temperature chỉnh độ đa dạng. Muốn biết đúng hay sai thì phải kiểm chứng.

# Tóm tắt

- LLM cắt văn bản thành token: cả từ, mảnh từ hoặc ký tự.
- Nó viết bằng vòng lặp: đọc đoạn đang có, tính xác suất, chọn một token, gắn vào cuối, lặp lại.
- Temperature thấp cho câu ổn định, cao cho câu đa dạng; không mức nào bảo đảm câu đúng.
- Pretraining học rộng, fine-tuning học theo việc, deployment chỉ trả lời. Trò chuyện không làm tham số thay đổi.
- Bài tiếp theo: `003-llm-limits` — vì sao LLM nói sai mà vẫn nghe chắc chắn.
