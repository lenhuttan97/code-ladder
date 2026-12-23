---
title: "Chọn mô hình theo số đo"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/015-tokens-and-cost
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
  - https://huggingface.co/docs/hub/model-cards
  - https://platform.claude.com/docs/en/models/overview  # danh sách mô hình, giá, độ trễ tương đối (đọc 2026-12-23)
  - https://docs.ollama.com/  # chạy mô hình mở trên máy
video:
  youtube: null
  tiktok: null
---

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

```python
import json

cards = json.load(open("model_cards.json", encoding="utf-8"))["models"]
print(f"{'mô hình':24} {'tham số':7} {'context':>8} {'lượng tử':8} giấy phép")
for name, card in cards.items():
    print(f"{name:24} {card['parameters']:7} {card['context']:8} {card['quantization']:8} {card['license']}")
```

```
mô hình                  tham số  context lượng tử giấy phép
llama3.1:8b              8.0B      131072 Q4_K_M   Llama 3.1 Community License
bonsai-2:9b              9.0B      262144 Q2_0     Apache 2.0
qwen2.5-coder:1.5b-base  1.5B       32768 Q4_K_M   Apache 2.0
```

Hai mô hình cỡ gần nhau nhưng khác nhiều: giấy phép Apache 2.0 rộng rãi, còn giấy phép Llama có điều kiện riêng phải đọc.

## Đo trên cùng bộ câu

`measure_models.py` hỏi mỗi mô hình 12 tin nhắn khách, với `temperature` 0 để lần chạy sau gần lần trước:

```python
def chat(model: str, text: str) -> str:
    body = {"model": model, "stream": False, "think": False, "options": {"temperature": 0, "seed": 1},
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["message"]["content"].strip()


def main():
    result = {"measured_on": datetime.date.today().isoformat(),
              "machine": f"CPU {os.cpu_count()} luồng, không GPU", "cases": len(CASES), "models": {}}
    for model in MODELS:
        chat(model, "xin chào")  # nạp mô hình trước khi đo
        rows = []
        for text, expected in CASES:
            start = time.perf_counter()
            answer = chat(model, text)
            rows.append({"text": text, "expected": expected, "answer": answer,
                         "seconds": round(time.perf_counter() - start, 2)})
        result["models"][model] = {
            "correct": sum(row["answer"] == row["expected"] for row in rows),
            "median_seconds": round(statistics.median(row["seconds"] for row in rows), 2),
            "rows": rows,
        }
    with open("results.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)
```

`report.py` đọc kết quả:

```python
import json

data = json.load(open("results.json", encoding="utf-8"))
print(f"Đo ngày {data['measured_on']}, {data['machine']}, {data['cases']} câu")
for model, result in data["models"].items():
    print(f"\n{model}: đúng {result['correct']}/{data['cases']}, trung vị {result['median_seconds']} giây")
    for row in result["rows"]:
        if row["answer"] != row["expected"]:
            print(f"  sai: {row['text']!r} -> {row['answer']!r} (đúng: {row['expected']})")
```

```
Đo ngày 2026-12-23, CPU 16 luồng, không GPU, 12 câu

llama3.1:8b: đúng 9/12, trung vị 1.64 giây
  sai: 'Sao đơn đứng ở kho ba ngày rồi?' -> 'other' (đúng: shipping)
  sai: 'Cho mình đổi địa chỉ nhận hàng' -> 'other' (đúng: shipping)
  sai: 'Mua hai tuần rồi còn trả được không?' -> 'other' (đúng: return)

bonsai-2:9b: đúng 11/12, trung vị 2.69 giây
  sai: 'Cho mình đổi địa chỉ nhận hàng' -> 'other' (đúng: shipping)
```

Đọc lỗi sai quan trọng hơn đọc điểm. Cả hai cùng đẩy câu đổi địa chỉ về `other`, nên có lẽ prompt chưa nói rõ đổi địa chỉ thuộc `shipping`: đó là chỗ sửa prompt, không phải chỗ đổi mô hình. Mô hình đúng nhiều hơn trên bộ này cũng chậm hơn; có đáng hay không tùy ngưỡng độ trễ của bạn. Thời gian đo còn phụ thuộc máy đang bận gì, nên chạy lại sẽ ra số khác.

## Chọn

```python
# Giá USD/1 triệu token và xếp hạng độ trễ: trang "Models overview", xem ngày 2026-12-23.
MODELS = [
    {"id": "claude-fable-5-2", "input": 8.00, "output": 40.00, "latency": 3, "context": 1_000_000},
    {"id": "claude-opus-5-6", "input": 4.00, "output": 20.00, "latency": 3, "context": 1_000_000},
    {"id": "claude-sonnet-5-6", "input": 2.00, "output": 10.00, "latency": 2, "context": 1_000_000},
    {"id": "claude-haiku-5-5", "input": 0.10, "output": 0.50, "latency": 1, "context": 1_000_000},
]  # latency: 1 nhanh nhất, 3 vừa phải. Giá Haiku là cho prompt tới 100.000 token.


def monthly(model: dict, input_tokens: int, output_tokens: int, calls: int) -> float:
    return (input_tokens * model["input"] + output_tokens * model["output"]) * calls / 1_000_000


def cheapest_passing(models: list, scores: dict, min_score: float, max_latency: int = 3):
    """Rẻ nhất trong các mô hình đạt ngưỡng trên bộ đánh giá CỦA BẠN; không có thì None."""
    passing = [m for m in models if scores.get(m["id"], 0) >= min_score and m["latency"] <= max_latency]
    return min(passing, key=lambda m: m["output"], default=None)


if __name__ == "__main__":
    # Điểm giả định để minh họa cách chọn; hãy thay bằng điểm đo trên bộ đánh giá của bạn.
    scores = {"claude-haiku-5-5": 0.86, "claude-sonnet-5-6": 0.93, "claude-opus-5-6": 0.97}
    for need in (0.80, 0.90, 0.99):
        chosen = cheapest_passing(MODELS, scores, need)
        if chosen is None:
            print(f"ngưỡng {need:.2f}: chưa mô hình nào đạt")
        else:
            print(f"ngưỡng {need:.2f}: {chosen['id']}, {monthly(chosen, 1000, 200, 100_000):,.0f} USD cho 100.000 lượt")
```

```
ngưỡng 0.80: claude-haiku-5-5, 20 USD cho 100.000 lượt
ngưỡng 0.90: claude-sonnet-5-6, 400 USD cho 100.000 lượt
ngưỡng 0.99: chưa mô hình nào đạt
```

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

`answers.py`:

```python
"""Lời giải phần Tự làm."""


def accuracy(rows: list) -> float:
    return sum(row["answer"] == row["expected"] for row in rows) / len(rows)


def confusions(rows: list) -> dict:
    counts = {}
    for row in rows:
        if row["answer"] != row["expected"]:
            pair = (row["expected"], row["answer"])
            counts[pair] = counts.get(pair, 0) + 1
    return counts


def allowed_licenses(cards: dict, allowed: set) -> list:
    return sorted(name for name, card in cards.items() if card["license"] in allowed)


def fits_context(cards: dict, tokens: int) -> list:
    return sorted(name for name, card in cards.items() if card["context"] >= tokens)
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Kết luận từ vài câu.**

`misconception_small_sample.py`:

```python
import json

data = json.load(open("results.json", encoding="utf-8"))
scores = sorted((result["correct"] for result in data["models"].values()), reverse=True)
print(f"Một câu đáng {1 / data['cases']:.0%} điểm.")
print(f"Hai mô hình chênh {scores[0] - scores[1]} câu, tức {(scores[0] - scores[1]) / data['cases']:.0%}.")
```

```
Một câu đáng 8% điểm.
Hai mô hình chênh 2 câu, tức 17%.
```

Chênh lệch chỉ là vài câu, và đổi cách viết nhãn hay prompt có thể đảo thứ tự. Sửa: tăng số câu lấy từ việc thật, và đo lại mỗi khi prompt đổi.

**Chọn chỉ theo giá.**

`misconception_price_only.py`:

```python
from choose import MODELS

cheapest = min(MODELS, key=lambda m: m["output"])
print("Chỉ nhìn giá:", cheapest["id"])

# Hai con số giả định cho một mô hình rẻ bất kỳ, không phải số đo của mô hình nào ở trên.
wrong_rate, minutes, calls = 0.20, 3, 1000
hours = calls * wrong_rate * minutes / 60
print(f"Giả sử một mô hình rẻ sai {wrong_rate:.0%} của {calls} lượt, mỗi lượt sai sửa tay {minutes} phút: {hours:.0f} giờ")
```

```
Chỉ nhìn giá: claude-haiku-5-5
Giả sử một mô hình rẻ sai 20% của 1000 lượt, mỗi lượt sai sửa tay 3 phút: 10 giờ
```

Tiền token rẻ có thể không bù được công sửa sai. Cả tỉ lệ sai 20% lẫn 3 phút đều là giả định để minh họa; hãy thay bằng số bạn đo được.

**Quên trường hợp không mô hình nào đạt.**

`broken_no_score.py`:

```python
import sys

from choose import MODELS, cheapest_passing

sys.tracebacklimit = 0

chosen = cheapest_passing(MODELS, {}, 0.9)
print(chosen["id"])
```

```
TypeError: 'NoneType' object is not subscriptable
```

Sửa: kiểm tra `None`, rồi cải thiện prompt, hạ yêu cầu, hoặc để người làm.

# Tóm tắt

- Đọc giấy phép, giới hạn và cách đánh giá trong model card.
- Đóng và mở khác nhau ở vận hành, chi phí và nơi dữ liệu đi.
- Đo độ đúng và độ trễ trên bộ câu của chính bạn, đọc từng lỗi sai.
- Chọn cái rẻ nhất đạt ngưỡng.

Bài tiếp theo: `019-ollama-local`, chạy và gọi mô hình trên máy của bạn.
