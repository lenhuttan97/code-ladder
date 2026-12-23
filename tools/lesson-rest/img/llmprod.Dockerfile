FROM ladder-llmapi
RUN pip install --no-cache-dir --root-user-action=ignore "fastapi==0.168.4" uvicorn==0.58.0
