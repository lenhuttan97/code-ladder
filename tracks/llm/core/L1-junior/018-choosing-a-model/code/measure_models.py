"""Chạy cùng một bộ câu trên hai mô hình cục bộ, ghi độ đúng và thời gian vào results.json.

Cần Ollama đang chạy: python3 measure_models.py
"""
import datetime
import json
import os
import statistics
import time
import urllib.request

MODELS = ["llama3.1:8b", "bonsai-2:9b"]
SYSTEM = "Phân loại tin nhắn khách. Chỉ trả lời đúng một nhãn: shipping, return, other."
CASES = [
    ("Đơn của mình chưa tới", "shipping"),
    ("Shipper gọi mà mình không nghe được, giao lại giúp nhé", "shipping"),
    ("Sao đơn đứng ở kho ba ngày rồi?", "shipping"),
    ("Cho mình đổi địa chỉ nhận hàng", "shipping"),
    ("Áo bị chật, mình muốn đổi size", "return"),
    ("Hàng bị vỡ, hoàn tiền cho mình", "return"),
    ("Giày giao nhầm màu, gửi trả thế nào?", "return"),
    ("Mua hai tuần rồi còn trả được không?", "return"),
    ("Cửa hàng mở cửa mấy giờ?", "other"),
    ("Bên bạn có tuyển cộng tác viên không?", "other"),
    ("Cảm ơn shop, hàng đẹp lắm", "other"),
    ("Có mã giảm giá tháng này không?", "other"),
]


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


if __name__ == "__main__":
    main()
