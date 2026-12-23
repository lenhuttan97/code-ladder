FROM python:3.14-slim
RUN pip install --no-cache-dir --root-user-action=ignore pytest==9.2.0 "fastapi==0.168.4" uvicorn==0.58.0 httpx==0.29.0 pydantic==2.14.4 pydantic-settings==2.16.4 sqlalchemy==2.1.10 alembic==1.20.1 django==6.1.4 djangorestframework==3.18.3 pytest-django==4.14.0 python-multipart==0.0.37
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
