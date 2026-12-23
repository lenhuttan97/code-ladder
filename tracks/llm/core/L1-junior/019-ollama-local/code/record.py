"""Chạy thật một lần và lưu các con số vào measured.json (không lưu câu chữ của mô hình)."""
import datetime
import json
import os
import subprocess

from ollama import OllamaError, chat, chat_stream, tokens_per_second

MODEL = "llama3.1:8b"
HELLO = [{"role": "user", "content": "Kể ba loại trái cây."}]
LONG = [
    {"role": "system", "content": "Mã bí mật là XOAI-42. Nhớ kỹ."},
    {"role": "user", "content": "Đây là tài liệu dài: " + "Cửa hàng mở cửa từ 8 giờ. " * 300},
    {"role": "assistant", "content": "Đã đọc."},
    {"role": "user", "content": "Mã bí mật là gì?"},
]


def main():
    reply = chat(MODEL, HELLO, temperature=0, num_predict=60)
    parts = list(chat_stream(MODEL, HELLO, temperature=0, num_predict=60))
    short = chat(MODEL, LONG, temperature=0, num_predict=30, num_ctx=512)
    full = chat(MODEL, LONG, temperature=0, num_predict=30, num_ctx=8192)
    chat(MODEL, HELLO, num_predict=1)  # nạp lại với context mặc định trước khi xem ps
    try:
        chat("no-such-model", HELLO)
        missing = None
    except OllamaError as problem:
        missing = str(problem)
    ps = subprocess.run(["ollama", "ps"], capture_output=True, text=True, check=True).stdout
    result = {
        "measured_on": datetime.date.today().isoformat(),
        "machine": f"CPU {os.cpu_count()} luồng, không GPU",
        "model": MODEL,
        "reply_fields": sorted(reply),
        "eval_count": reply["eval_count"],
        "tokens_per_second": round(tokens_per_second(reply), 1),
        "stream_lines": len(parts),
        "num_ctx_512": {"prompt_tokens": short["prompt_eval_count"],
                        "found_code": "XOAI-42" in short["message"]["content"]},
        "num_ctx_8192": {"prompt_tokens": full["prompt_eval_count"],
                         "found_code": "XOAI-42" in full["message"]["content"]},
        "missing_model_error": missing,
        "ollama_ps": [line.rstrip() for line in ps.splitlines() if line.startswith(("NAME", MODEL))],
    }
    with open("measured.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
