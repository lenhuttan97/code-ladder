"""Đo thật trên Ollama: mô hình cục bộ dùng lại phần đầu prompt đã xử lý. Ghi latency.json.

python3 record.py  (cần Ollama)
"""
import datetime
import json
import urllib.request

from policy import QUESTIONS, SYSTEM

MODEL = "llama3.1:8b"


def ask(system: str, question: str) -> dict:
    body = {"model": MODEL, "stream": False,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": question}],
            "options": {"temperature": 0, "seed": 1, "num_predict": 1, "num_ctx": 4096}}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        reply = json.load(response)
    return {"prompt_tokens": reply["prompt_eval_count"], "seconds": round(reply["prompt_eval_duration"] / 1e9, 2)}


def main():
    log = {"model": MODEL, "measured_on": datetime.date.today().isoformat()}
    ask("Xin chào", "Xin chào")  # nạp mô hình, không tính
    log["static_first"] = [ask(SYSTEM, question) for question in QUESTIONS]
    log["clock_first"] = [ask(f"Bây giờ là 10:00:0{i}.\n" + SYSTEM, q) for i, q in enumerate(QUESTIONS)]
    with open("latency.json", "w", encoding="utf-8") as output:
        json.dump(log, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
