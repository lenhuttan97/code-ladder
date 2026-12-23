"""Gọi mô hình thật. Câu chữ và thời gian khác nhau giữa các lần chạy."""
from ollama import OllamaError, chat_stream, installed_models, tokens_per_second

MODEL = "llama3.1:8b"


def main():
    try:
        models = installed_models()
    except OllamaError as problem:
        print("BỎ QUA phần chạy thật:", problem)
        return
    if MODEL not in models:
        print(f"BỎ QUA phần chạy thật: chưa có {MODEL}. Tải bằng: ollama pull {MODEL}")
        return
    question = [{"role": "user", "content": "Ollama là gì? Trả lời một câu."}]
    for part in chat_stream(MODEL, question, temperature=0, num_predict=80):
        print(part["message"]["content"], end="", flush=True)
    print(f"\n{part['eval_count']} token, {tokens_per_second(part):.1f} token/giây")


if __name__ == "__main__":
    main()
