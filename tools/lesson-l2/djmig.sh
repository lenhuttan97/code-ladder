#!/usr/bin/env bash
# djmig.sh <lesson folder> <app> [name]: generate migrations inside a container
C=$(cd "$(dirname "$0")/../.." && pwd)/tracks/python/django/L2-mid/$1/code
docker run --rm -u $(id -u):$(id -g) -e DATABASE_PATH=:memory: -v $C:/src -w /src ladder-pyweb python manage.py makemigrations $2 ${3:+-n $3} | tail -8
sed -i '1{/^# Generated/d}' $C/$2/migrations/0*.py
