FROM python:3.14-slim
RUN pip install --no-cache-dir --root-user-action=ignore anthropic==2.25.0 pydantic==2.14.4 httpx==0.29.0 pytest==9.2.0 mcp==2.4.1 numpy==2.5.5 "psycopg[binary]==3.3.10"
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
