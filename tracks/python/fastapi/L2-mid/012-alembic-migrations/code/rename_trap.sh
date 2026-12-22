dir=$(mktemp -d); cp -r project/. "$dir"; cd "$dir"
alembic upgrade head > /dev/null 2>&1
sed -i 's/    name: Mapped/    full_name: Mapped/' models.py
alembic revision --autogenerate -m "rename" --rev-id 0003 > /dev/null 2>&1
grep -E 'add_column|drop_column' migrations/versions/0003_rename.py | head -2 | sed -E 's/^ +//'
