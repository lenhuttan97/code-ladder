---
title: "LLM hoạt động thế nào"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/001-what-is-generative-ai
status: draft
scene3d: null
sources:
  - tài liệu AI Fluency "DD1 Handout: Overview of Generative AI" và "AI Fluency Key Terminology Cheat Sheet"  # Rick Dakan, Joseph Feller và Anthropic, 2025, CC BY-NC-SA 4.0, file trong myBooks/llm/anthropic-ai-fluency/
  - Build a Large Language Model (From Scratch) (Sebastian Raschka), 2025, ch. 1  # đọc thêm: tổng quan về LLM và pretraining; chưa đối chiếu số trang
  - Hands-On Large Language Models (Alammar, Grootendorst), 1st ed., ch. 1–2  # đọc thêm: token và cách mô hình đoán chữ kế tiếp; chưa đối chiếu số trang
license_note: Bài này diễn giải lại tài liệu CC BY-NC-SA 4.0 của Rick Dakan, Joseph Feller và Anthropic, nên giữ cùng giấy phép CC BY-NC-SA 4.0.
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kể ba giai đoạn của một LLM: huấn luyện trước (pretraining), tinh chỉnh (fine-tuning), triển khai (deployment), mỗi giai đoạn làm gì.
- Giải thích bằng lời của mình rằng LLM học bằng cách đoán chữ kế tiếp.
- Chạy một chương trình Python nhỏ đoán từ kế tiếp bằng cách đếm, và đọc kết quả.
- Nói được tham số "temperature" làm câu trả lời thay đổi thế nào.

# Giải thích

Ở bài 001 bạn đã biết AI tạo sinh tạo ra nội dung mới, và LLM là loại làm việc với chữ. Bài này mở "cái hộp" ra một chút: LLM học bằng cách nào mà viết được cả một email? Bài không cần toán và không cần biết lập trình sâu. Phần Python chỉ dùng thư viện chuẩn để bạn nhìn thấy ý tưởng.

## 1. Ý tưởng cốt lõi: đoán chữ kế tiếp

Hãy tưởng tượng bạn nhắn "Hôm nay trời rất" rồi dừng lại. Hầu hết người nói tiếng Việt sẽ đoán tiếp "đẹp", "nóng" hoặc "lạnh", chứ không đoán "bàn". Bạn đoán được vì đã đọc rất nhiều câu tương tự.

LLM làm đúng việc đó, ở quy mô khổng lồ: nhìn đoạn chữ đã có, rồi đoán chữ kế tiếp phù hợp nhất. Viết cả đoạn văn chỉ là lặp lại: đoán một chữ, thêm vào, đoán chữ tiếp theo.

## 2. Ba giai đoạn

| Giai đoạn | Chuyện gì xảy ra | Kết quả |
|---|---|---|
| Huấn luyện trước (pretraining) | Mô hình đọc hàng tỷ ví dụ văn bản và học đoán cái gì đứng tiếp theo | Hiểu biết chung về ngôn ngữ và nhiều lĩnh vực |
| Tinh chỉnh (fine-tuning) | Huấn luyện thêm để làm theo chỉ dẫn, hữu ích hơn và tránh nội dung có hại | Trả lời như một trợ lý |
| Triển khai (deployment) | Người dùng đưa prompt, mô hình sinh câu trả lời dựa trên mẫu đã học | Chatbot bạn đang dùng |

Ví dụ: giống như một bạn học sinh. Giai đoạn đọc thật nhiều sách là pretraining. Giai đoạn thầy cô dạy cách trả lời lịch sự, đúng yêu cầu đề bài là fine-tuning. Giai đoạn đi thi là deployment.

Hai điều cần nhớ:

- Mọi kiến thức của mô hình đến từ giai đoạn đầu. Sau khi huấn luyện xong, khi trò chuyện với bạn nó không tự đi đọc thêm.
- Mô hình được tinh chỉnh để *hữu ích*, không phải để *chắc chắn đúng*.

## 3. Tham số và temperature

Bên trong, LLM là mạng nơ-ron với hàng tỷ **tham số** (parameter): các giá trị số quyết định cách nó xử lý chữ. Bạn không cần biết chi tiết, chỉ cần biết: tham số sinh ra từ huấn luyện, không phải do ai viết tay.

Khi đoán chữ kế tiếp, mô hình thường có nhiều lựa chọn với khả năng khác nhau. Cài đặt **temperature** điều khiển mức ngẫu nhiên:

- temperature thấp: chọn lựa chọn khả năng cao nhất, câu trả lời ổn định và dễ đoán;
- temperature cao: cho phép lựa chọn bất ngờ hơn, câu trả lời đa dạng và "sáng tạo" hơn, nhưng dễ lạc đề hơn.

## 4. Bản thu nhỏ: đoán từ kế tiếp bằng cách đếm

Một LLM thật rất lớn. Nhưng ý tưởng "đoán từ kế tiếp theo mẫu đã thấy" có thể làm thu nhỏ trong vài dòng Python. Cách làm: cho chương trình đọc vài câu, đếm xem sau mỗi từ hay đứng từ nào, rồi trả lời bằng từ đứng sau nhiều nhất.

Đây **không phải** LLM: nó chỉ nhìn một từ phía trước, không có tham số học từ hàng tỷ ví dụ. Nhưng nó cho thấy hai sự thật quan trọng: câu trả lời phản ánh dữ liệu đã thấy, và với từ chưa thấy bao giờ thì nó không biết gì.

# Ví dụ

Các file dưới đây nằm trong `code/`; chạy `bash code/run.sh` để kiểm tra tất cả. Cần Python 3 (thư viện chuẩn, không cài thêm).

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

Vì sao viết thế này?

- `after["tôi"]` đếm từ đứng sau "tôi" trong năm câu: "thích" ba lần, "muốn" một lần, "học" một lần.
- `predict("tôi")` trả về "thích" vì đó là từ đứng sau nhiều nhất.
- `predict("học")` trả về "lập": sau "học" có "lập" hai lần và "tiếng" một lần.
- `predict("xin")` trả về `None` vì "xin" chưa xuất hiện trong dữ liệu: mô hình không biết gì về nó.

## Cùng làm (We Do): sinh cả câu

Ý tưởng: lặp lại việc đoán, mỗi lần dùng từ vừa đoán làm đầu vào. Hoàn thành hàm `generate`:

```python
def generate(start, length):
    result = [start]
    for _ in range(length):
        next_word = ____          # BẠN ĐIỀN 1: đoán từ kế tiếp của từ cuối cùng trong result
        if next_word is None:
            break
        result.____(next_word)    # BẠN ĐIỀN 2: thêm từ vừa đoán vào cuối danh sách
    return " ".join(result)


print(generate("tôi", 4))
```

Gợi ý: `predict` nhận một từ; từ cuối của danh sách là `result[-1]`; thêm vào cuối danh sách dùng `append`.

Đáp án (file `we_do_next_word.py`, đã chạy và kiểm tra):

```python
next_word = predict(result[-1])
result.append(next_word)
```

Kết quả:

```text
tôi thích học lập trình
```

Chương trình đã "viết" ra một câu, từng từ một, giống LLM làm ở quy mô lớn hơn nhiều.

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

Vì sao: từ "xin" không có trong dữ liệu đã đếm. Cách sửa: kiểm tra `if word not in after` trước, như hàm `predict`. Ý rộng hơn: LLM thật không báo lỗi như vậy mà vẫn đoán ra một câu, nên rất dễ đoán sai mà nghe hợp lý (bài 003).

## 2. Hiểu lầm: "mô hình tra cứu câu trả lời trong kho"

Nghĩ sai: LLM giống kho câu trả lời, hỏi gì lấy ra câu đó. Thực tế: nó tạo câu mới từ từng bước đoán chữ kế tiếp, nên cùng một câu hỏi có thể ra câu trả lời hơi khác nhau, nhất là khi temperature cao.

## 3. Hiểu lầm: "trò chuyện xong, mô hình tự học thêm"

Nghĩ sai: mỗi lần bạn sửa lỗi cho chatbot, nó nhớ mãi và giỏi lên. Thực tế: kiến thức đến từ huấn luyện đã xong từ trước. Trong một cuộc trò chuyện, nó chỉ dùng những gì bạn đưa vào cuộc trò chuyện đó.

## 4. Hiểu lầm: "đoán chữ kế tiếp thì chẳng làm được việc gì hay"

Nghĩ sai: đoán chữ chỉ là trò đơn giản. Thực tế: để đoán chữ kế tiếp tốt trên hàng tỷ ví dụ, mô hình phải học cả ngữ pháp, nhiều kiến thức và cách trình bày. Việc đơn giản ở quy mô lớn tạo ra khả năng rất rộng, nhưng không đảm bảo đúng.

# Tóm tắt

- LLM học bằng cách đoán chữ kế tiếp trên hàng tỷ ví dụ; viết cả đoạn là lặp lại việc đó.
- Ba giai đoạn: huấn luyện trước (học mẫu ngôn ngữ), tinh chỉnh (làm theo chỉ dẫn, hữu ích, tránh hại), triển khai (trả lời prompt).
- Temperature thấp cho câu trả lời ổn định; cao cho câu trả lời đa dạng nhưng dễ lạc đề.
- Bản thu nhỏ bằng cách đếm cho thấy: câu trả lời phản ánh dữ liệu đã thấy, và thứ chưa thấy thì không biết.
- Bài tiếp theo: `003-llm-limits` — vì sao LLM có thể nói sai mà vẫn nghe chắc chắn.
