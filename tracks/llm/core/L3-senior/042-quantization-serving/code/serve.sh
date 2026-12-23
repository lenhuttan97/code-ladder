#!/usr/bin/env bash
# NOT RUN for this lesson: needs a GPU. Commands as in the vLLM quickstart.
pip install vllm
vllm serve Qwen/Qwen2.5-1.5B-Instruct # an OpenAI-compatible server on port 8000

# from another terminal:
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{"model": "Qwen/Qwen2.5-1.5B-Instruct", "messages": [{"role": "user", "content": "Xin chào"}]}'
