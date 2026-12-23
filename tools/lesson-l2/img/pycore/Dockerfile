FROM python:3.14-slim
RUN pip install --no-cache-dir --root-user-action=ignore pytest==9.2.0 mypy==2.5.0 ruff==0.17.8 poetry==2.5.3 uv==0.14.0 build==1.6.1 twine==7.0.0 hatchling==1.33.0
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
