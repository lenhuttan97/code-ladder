import sys

import ollama

sys.tracebacklimit = 0
ollama.URL = "http://127.0.0.1:1"  # cổng không có ai nghe, giống như chưa chạy Ollama

ollama.chat("llama3.1:8b", [{"role": "user", "content": "Chào"}])
