dir=$(mktemp -d); cp -r project/. "$dir"; cd "$dir"
alembic upgrade head > /dev/null 2>&1
echo '    phone: Mapped[str | None] = mapped_column(String(20))' >> models.py
echo '$ alembic check'
alembic check 2>&1 | grep -o "New upgrade operations detected"
echo '$ alembic revision --autogenerate -m "add phone" --rev-id 0003'
alembic revision --autogenerate -m "add phone" --rev-id 0003 > /dev/null 2>&1
sed -n '/^revision/,$p' migrations/versions/0003_add_phone.py
