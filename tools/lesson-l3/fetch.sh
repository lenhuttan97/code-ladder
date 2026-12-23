#!/usr/bin/env bash
# Isolated tools for writing the L3 lessons. Nothing is installed system-wide.
T=$(dirname "$(readlink -f "$0")"); cd "$T"; mkdir -p logs
( uv venv -q --clear py && VIRTUAL_ENV=$T/py uv pip install -q mypy pytest fastapi 'uvicorn[standard]' httpx sqlalchemy alembic django djangorestframework celery redis pika confluent-kafka 'psycopg[binary]' pymysql pyjwt pytest-asyncio aiosqlite; echo "py $?" ) > logs/py.log 2>&1 &
( V=$(curl -s https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/maven-metadata.xml | grep -oE '<version>3\.9\.[0-9]+<' | grep -oE '[0-9.]+[0-9]' | sort -V | tail -1)
  U=https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/$V/apache-maven-$V-bin.tar.gz
  curl -sSfLO $U && echo "$(curl -sf $U.sha512)  apache-maven-$V-bin.tar.gz" | sha512sum -c && tar xzf apache-maven-$V-bin.tar.gz && ln -sfn apache-maven-$V maven; echo "maven $V $?" ) > logs/mvn.log 2>&1 &
( for i in postgres:19 mysql:8.4 redis:8 rabbitmq:4-management apache/kafka:latest; do docker pull -q $i || echo "FAIL $i"; done; echo done ) > logs/docker.log 2>&1 &
( for p in typescript @types/node express @nestjs/core react next expo react-native vitest supertest prisma pg zod; do echo "$p $(npm view $p version)"; done ) > logs/npm.log 2>&1 &
wait
