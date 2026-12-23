"""Lấy câu trả lời thật của một mô hình cục bộ cho bộ đánh giá: python3 record.py (cần Ollama)."""
import datetime
import json
import urllib.request

from bot import SYSTEM
from evaluate import load_cases

MODEL = "llama3.1:8b"


def ask(question: str) -> str:
    body = {"model": MODEL, "stream": False, "options": {"temperature": 0, "seed": 1, "num_predict": 150},
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["message"]["content"]


def main():
    result = {"model": MODEL, "measured_on": datetime.date.today().isoformat(),
              "answers": {case["question"]: ask(case["question"]) for case in load_cases()}}
    with open("run_2026-12-23.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
