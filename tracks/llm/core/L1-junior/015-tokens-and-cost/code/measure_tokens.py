"""Đếm token thật bằng tokenizer của hai mô hình chạy trên Ollama, ghi vào token_counts.json.

Chỉ cần chạy lại khi muốn đo mô hình khác: python3 measure_tokens.py (cần Ollama đang chạy).
"""
import datetime
import json
import urllib.request

OLLAMA = "http://127.0.0.1:11434"
MODELS = ["llama3.1:8b", "qwen2.5-coder:1.5b-base"]
PAIRS = [
    ("Xin chào, hôm nay bạn thế nào?", "Hello, how are you today?"),
    ("Tôi muốn đặt một bàn cho bốn người vào tối thứ Bảy.", "I want to book a table for four on Saturday evening."),
    ("Đơn hàng của tôi bị giao trễ ba ngày.", "My order arrived three days late."),
    ("Hãy tóm tắt báo cáo này thành năm gạch đầu dòng.", "Summarize this report in five bullet points."),
    ("Mô hình ngôn ngữ dự đoán token kế tiếp dựa trên ngữ cảnh.", "A language model predicts the next token from its context."),
    ("Vui lòng không chia sẻ mật khẩu của bạn với bất kỳ ai.", "Please do not share your password with anyone."),
]


def count(model: str, text: str) -> int:
    body = {"model": model, "prompt": text, "raw": True, "stream": False, "options": {"num_predict": 1}}
    request = urllib.request.Request(f"{OLLAMA}/api/generate", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["prompt_eval_count"]


def main():
    result = {"measured_on": datetime.date.today().isoformat(), "models": {}}
    for model in MODELS:
        start = count(model, "a") - 1  # token đánh dấu đầu văn bản mà Ollama thêm vào
        result["models"][model] = [
            {"vi": vi, "en": en, "vi_tokens": count(model, vi) - start, "en_tokens": count(model, en) - start}
            for vi, en in PAIRS
        ]
    with open("token_counts.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
