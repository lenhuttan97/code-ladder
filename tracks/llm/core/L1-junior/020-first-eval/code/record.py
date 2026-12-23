"""Chạy hai prompt trên mô hình thật qua Ollama và lưu câu trả lời.

python3 record.py  (cần Ollama đang chạy). Kết quả đổi theo mô hình và phiên bản Ollama.
"""
import datetime
import json
import urllib.request

from grade import load_cases
from prompts import PROMPTS

MODEL = "llama3.1:8b"


def ask(system: str, text: str) -> str:
    body = {"model": MODEL, "stream": False, "options": {"temperature": 0, "seed": 1, "num_predict": 30},
            "messages": [{"role": "system", "content": system},
                         {"role": "user", "content": f"<message>{text}</message>"}]}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["message"]["content"]


def main():
    cases = load_cases()
    result = {"model": MODEL, "measured_on": datetime.date.today().isoformat(),
              "answers": {name: {str(c["id"]): ask(prompt, c["text"]) for c in cases}
                          for name, prompt in PROMPTS.items()}}
    with open("run_2026-12-23.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
